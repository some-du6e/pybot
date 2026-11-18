"""More Weather second aspects (task #700): invented asks must reach the right entry in
knowledge/weather/aspects_more.py, and near misses (a kitchen sink, protein powder, dog grooming,
a hockey team) must not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.weather import aspects_more
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(aspects_more.ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("How strong is a gale in miles per hour?", "weather.wind.gale_speeds"),
    ("What is the strongest wind gust ever recorded on Earth?", "weather.wind.record_speeds"),
    ("How come it's so windy today?", "weather.wind.why_so_windy"),
    ("Why does Ireland give its storms names?", "weather.storms.uk_storm_names"),
    ("When is avalanche risk highest after a snowstorm?", "weather.snow.avalanche_timing"),
    ("Why does Buffalo get so much lake effect snow?", "weather.snow.lake_effect"),
    ("How hot does it have to be to count as a heat wave?", "weather.heat.heat_wave_definition"),
    ("Why do heat waves seem to happen more often now?", "weather.heat.heat_waves_worse"),
    ("What should my toddler wear in the snow when it's freezing?", "weather.wear.baby_cold"),
    ("Is Venice really sinking?", "weather.climate.city_underwater"),
    ("What time of day is the sun strongest?", "weather.sun.strongest_hours"),
    ("Is it too cold for the kids to play outside today?", "weather.cold.too_cold_outside"),
    ("What does a powder day mean for skiers?", "weather.snow.powder"),
    ("How do resorts groom the ski runs overnight?", "weather.snow.slope_grooming"),
    ("What's the difference between a microburst and a tornado?", "weather.storms.microburst"),
    ("Is an inch of rain considered a lot?", "weather.rain.heavy_rain_rates"),
    ("How long does a typical thunderstorm last?", "weather.storms.how_long_storms_last"),
    ("What happens in the eye of a hurricane?", "weather.storms.hurricane_eye"),
    ("Is it safe to drive over a bridge in strong winds?", "weather.wind.driving_high_winds"),
    ("Why can you smell a storm coming?", "weather.storms.smell_before"),
]

MISSES = [
    ("My kitchen sink in Miami is clogged, what do I do?", "weather.climate.city_underwater"),
    ("Which protein powder is best for building muscle?", "weather.snow.powder"),
    ("How often should I get my dog groomed?", "weather.snow.slope_grooming"),
    ("Did the Colorado Avalanche win last night?", "weather.snow.avalanche_timing"),
    ("What should I pack in an avalanche kit?", "weather.snow.avalanche_timing"),
    ("What's the wind speed going to be today?", "weather.wind.record_speeds"),
    ("Is it too cold to walk my dog?", "weather.cold.too_cold_outside"),
    ("How should I dress my baby for bed in winter?", "weather.wear.baby_cold"),
    ("How do I keep my dog cool in a heat wave?", "weather.heat.heat_wave_definition"),
    ("How long does a hurricane last?", "weather.storms.how_long_storms_last"),
    ("Is it safe to drive in the rain when it's windy?", "weather.wind.driving_high_winds"),
    ("Why does my laundry smell before it dries?", "weather.storms.smell_before"),
    ("What's the best time of day to tan?", "weather.sun.strongest_hours"),
]


class WeatherAspectsMoreTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            self.assertEqual(route(msg)[0], want, msg)

    def test_misses(self):
        for msg, avoid in MISSES:
            self.assertNotEqual(route(msg)[0], avoid, msg)

    def test_city_answer_names_the_city(self):
        self.assertIn("MOSE", route("Will Venice be underwater one day?")[1])
        self.assertIn("Miami Beach", route("Will Miami be underwater by 2050?")[1])
        self.assertIn("2050", route("Will coastal cities be underwater soon?")[1])


if __name__ == "__main__":
    unittest.main()
