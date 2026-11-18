"""Weather asks of the third #700 batch (knowledge/weather/storm_power.py, sun_wind_asks.py): invented
asks reach the right entry, and near misses (a sports fan, dating red flags, an expired bottle, a pool
lounger, a power plant) do not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.weather import storm_power, sun_wind_asks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(storm_power.ENTRIES) + list(sun_wind_asks.ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("The power's been out since noon. Is the stuff in my fridge still okay?", "weather.storms.fridge_food_outage"),
    ("We had a blackout overnight and the ice cream thawed. Can I refreeze it?", "weather.storms.fridge_food_outage"),
    ("Can I keep my generator on the porch during the outage?", "weather.storms.generator_safety"),
    ("There's a downed power line lying in my yard after the storm. What do I do?",
     "weather.storms.downed_power_line"),
    ("My dad says to crack the windows when a tornado comes. Is that right?", "weather.storms.tornado_windows"),
    ("Is it dangerous to make a call on my landline when there's lightning?", "weather.storms.phone_in_lightning"),
    ("Do I need to unplug everything when a thunderstorm rolls in?", "weather.storms.unplug_electronics"),
    ("What happened in 2020 when there were more storms than names?", "weather.storms.names_run_out"),
    ("Why aren't twisters named?", "weather.storms.tornado_names"),
    ("Which US city is the cloudiest?", "weather.sun.cloudiest_places"),
    ("Can I get sunburned sitting next to a window at the office?", "weather.sun.through_window"),
    ("It snowed a foot overnight. Do I need to brush the snow off my solar panels?", "weather.sun.solar_snow"),
    ("Are solar panels less efficient when it's really hot out?", "weather.sun.solar_temperature"),
    ("How often should the kids put on more sunscreen at the pool?", "weather.sun.sunscreen_reapply"),
    ("The lifeguard put up a yellow flag. Can we still swim?", "weather.beach.flags"),
    ("Is a sunbed session before my holiday a good idea?", "weather.sun.tanning_beds"),
    ("What do gusty winds mean on a forecast?", "weather.wind.gusts_vs_sustained"),
    ("At what speed does wind start damaging roofs?", "weather.wind.damaging_speeds"),
    ("A gale is coming. How do I stop my garden furniture blowing away?", "weather.wind.secure_outdoor_items"),
    ("I went skiing and now my face is red and raw from the wind. How do I treat it?", "weather.wind.windburn"),
    ("Is it worth running a box fan in a heat wave or does it just push hot air?", "weather.heat.fans"),
    ("Did the Wright brothers invent the wind tunnel?", "weather.wind.tunnel_first"),
    ("How big is the largest wind tunnel?", "weather.wind.tunnel_biggest"),
    ("Why do triathletes test their bikes in wind tunnels?", "weather.wind.tunnel_sports"),
]

MISSES = [
    "I'm a big fan of the Yankees. Who should I watch this season?",
    "What does it mean when a date shows red flags?",
    "Is there a red flag warning for wildfires today?",
    "How long does a bottle of sunscreen last before it expires?",
    "Can I reserve a sunbed at the hotel pool?",
    "How do power plants generate electricity with a generator?",
    "How long can milk sit out on the counter?",
    "How do I keep my umbrella from flipping inside out in the wind?",
    "What's the best phone for taking photos of lightning?",
    "How do solar panels work?",
    "What's the biggest city in the world?",
    "Who won the Formula 1 race last weekend?",
    "Should I charge my phone before the storm hits?",
    "What size generator do I need to run my fridge in an outage?",
    "Is it safe for the kids to play in the yard with a storm coming?",
    "What's the strongest wind gust ever recorded?",
]


class StormSunAsks(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg)[0], want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg)[0], "")

    def test_base_tan_gets_its_own_answer(self):
        note, text = route("Will getting a base tan before my trip stop me from burning?")
        self.assertEqual(note, "weather.sun.tanning_beds")
        self.assertIn("SPF 3 or 4", text)
        self.assertNotIn("tanning beds give off", text)

    def test_answers_are_short(self):
        for e in storm_power.ENTRIES + sun_wind_asks.ENTRIES:
            for a in e["answers"]:
                if isinstance(a, str):
                    with self.subTest(id=e["id"]):
                        self.assertLess(len(a), 480)


if __name__ == "__main__":
    unittest.main()
