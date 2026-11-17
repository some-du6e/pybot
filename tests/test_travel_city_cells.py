"""City cells (task #606 batch 4, knowledge/travel/city_cells.py): a city the place tables fold into
its country (Lisbon in Portugal, Seoul in Korea) answers how-many-days asks with its own plan, while
asks naming two cities, or the country too, keep the country's route."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import city_cells
from pybot.modules import travel_destinations as td


def ask(msg):
    return Bot(seed=4).respond(msg)


LANDS = [
    ("We only have a long weekend. Is that enough time for Lisbon?", "lisbon.duration", "Sintra"),
    ("How long should I stay in Seoul on my first trip?", "seoul.duration", "Gyeongbokgung"),
    ("How many nights do we need in Santorini?", "santorini.duration", "Oia"),
    ("I'm visiting Cusco in May. How many days should I plan?", "cusco.duration", "altitude"),
    ("How many days do I need for Marrakesh?", "marrakech.duration", "Jemaa el-Fnaa"),
]

COUNTRY = [
    ("How many days should we spend in Lisbon and Porto?", "portugal.duration"),
    ("We have a week in Portugal. How many days in Lisbon?", "portugal.duration"),
]


class CityCellsTest(unittest.TestCase):
    def test_city_duration_asks(self):
        for msg, note, needle in LANDS:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertEqual(c.note, note)
                self.assertIn(needle, c.text)

    def test_two_names_keep_the_country(self):
        for msg, note in COUNTRY:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, note)

    def test_itinerary_help_uses_the_city_plan(self):
        self.assertIn("Ayutthaya", ask("Can you help me plan an itinerary for Bangkok?").text)

    def test_cells_are_clean(self):
        td._load()
        aspects = {name for name, _ in td.ASPECTS}
        for name, cells in list(city_cells.CELLS.items()) + [(a, city_cells.CELLS[c]) for a, c in
                                                            city_cells.ALIASES.items()]:
            self.assertIn(name, td._NAMES, name)
            for aspect, text in cells.items():
                self.assertIn(aspect, aspects)
                self.assertLessEqual(len(text), 300, name)


if __name__ == "__main__":
    unittest.main()
