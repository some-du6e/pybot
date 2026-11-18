"""Weather asks of the fourth #700 batch (knowledge/weather/snow_ice_asks.py, climate_asks.py): invented
asks reach the right entry, and near misses (Christmas fake snow, pasta salt, a dog's paws, dog
sledding tours, future warming, natural gas, ski pass prices) do not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.weather import climate_asks, snow_ice_asks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(snow_ice_asks.ENTRIES) + list(climate_asks.ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("Our resort only has machine-made snow this year. Will it feel harder to ski on?",
     "weather.snow.manmade_vs_natural"),
    ("How much electricity do snow guns use?", "weather.snow.snowmaking_cost"),
    ("Are ski resorts going to disappear because of climate change?", "weather.snow.ski_seasons_climate"),
    ("Can I make snow ice cream with the snow from my yard?", "weather.snow.eat_snow"),
    ("How come it's so silent outside when it's snowing?", "weather.snow.quiet"),
    ("Why is the snow so crunchy this morning?", "weather.snow.squeak"),
    ("Any tips for digging a snow cave with my son?", "weather.snow.igloo_fort"),
    ("Do kids need a helmet for tobogganing?", "weather.snow.sledding"),
    ("Is it true no two snowflakes are alike?", "weather.snow.snowflakes_unique"),
    ("When should I put ice melt on my steps?", "weather.snow.salt_timing"),
    ("Should I get a two stage snowblower or a single stage one?", "weather.snow.snow_blower"),
    ("How do they decide whether to call a snow day?", "weather.snow.school_closures"),
    ("How long can you survive buried under an avalanche?", "weather.snow.avalanche_caught"),
    ("The avalanche forecast says moderate. Is that bad?", "weather.snow.avalanche_danger_scale"),
    ("Where can I learn avalanche rescue before ski touring?", "weather.snow.avalanche_course"),
    ("By how much has the world's average temperature gone up already?", "weather.climate.how_much_warmed"),
    ("How can scientists tell how warm the climate was in the ice age?", "weather.climate.past_temperatures"),
    ("Is global warming just part of a natural cycle?", "weather.climate.natural_cycles"),
    ("If icebergs melt, will the oceans rise?", "weather.climate.sea_ice"),
    ("How do satellites track sea level?", "weather.climate.sea_level_measured"),
]

MISSES = [
    "How do I make fake snow for a Christmas display?",
    "How much salt should I put in pasta water?",
    "Is road salt bad for my dog's paws?",
    "Can I book a dog sledding tour in Lapland?",
    "How much will the Earth warm by 2100?",
    "Is natural gas better for the climate than coal?",
    "How much do ski passes cost this season?",
    "What do deer eat when everything is covered in snow?",
    "Why are snowflake decorations popular at Christmas?",
    "Why does my bedroom floor creak so much?",
    "What should we pack for a ski trip?",
]


class SnowClimateAsks(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg)[0], want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg)[0], "")

    def test_six_sides_gets_the_lattice_answer(self):
        note, text = route("Why do snowflakes always have six sides?")
        self.assertEqual(note, "weather.snow.snowflakes_unique")
        self.assertTrue(text.startswith("Because of how water molecules"))

    def test_sea_ice_answer_follows_the_ask(self):
        self.assertIn("ice cubes", route("Does melting sea ice raise sea levels?")[1])
        self.assertIn("1979", route("Why is Arctic sea ice disappearing?")[1])

    def test_answers_are_short(self):
        for e in snow_ice_asks.ENTRIES + climate_asks.ENTRIES:
            for a in e["answers"]:
                if isinstance(a, str):
                    with self.subTest(id=e["id"]):
                        self.assertLess(len(a), 480)


if __name__ == "__main__":
    unittest.main()
