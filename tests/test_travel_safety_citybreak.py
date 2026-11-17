"""Safety asks about a known place get its safety cell (or its country's), and city-break asks
get the region's city-break cell, while a city break in one city gets that city's sights."""

import unittest

from pybot import Bot

MOD = "travel_destinations"

SAFETY = [
    ("We're flying to Portugal in May. Is it safe?", "portugal.safety"),
    ("We are visiting Florence in June. Is it safe?", "florence.safety"),
    ("Any safety tips for Cape Town?", "south_africa.safety"),
    ("What scams should I look out for in Marrakech?", "morocco.safety"),
    ("Is Seoul dangerous at night?", "korea.safety"),
    ("I'm visiting New Orleans next week. Is it safe to walk around at night?", "new_orleans.safety"),
    ("Are pickpockets a problem in Athens?", "greece.safety"),
    ("Is Yellowstone safe with the bison and bears?", "yellowstone.safety"),
]

CITY_BREAKS = [
    ("Can you suggest a good city break in the UK?", "uk.city_break"),
    ("We'd love a city trip somewhere in France. Which cities are best?", "france.city_break"),
    ("Planning a city getaway in Germany this winter, where should we go?", "germany.city_break"),
    ("What's a good city break in Europe for a long weekend?", "europe.city_break"),
]


class TravelSafetyCityBreakTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=0).respond(msg)

    def test_safety_asks(self):
        for msg, note in SAFETY:
            c = self.ask(msg)
            self.assertEqual((c.module, c.note), (MOD, note), msg)

    def test_city_break_asks(self):
        for msg, note in CITY_BREAKS:
            c = self.ask(msg)
            self.assertEqual((c.module, c.note), (MOD, note), msg)

    def test_city_break_in_a_city_gets_its_sights(self):
        c = self.ask("We're planning a city break in Madrid. What should we see?")
        self.assertEqual((c.module, c.note), (MOD, "madrid.attractions"))

    def test_practical_safe_asks_keep_their_cells(self):
        self.assertEqual(self.ask("Is it safe to drink the tap water in Greece?").note, "greece.water")
        self.assertEqual(self.ask("Is it safe to drive in Ireland?").note, "ireland.driving")

    def test_no_place_city_break_stays_with_the_list(self):
        c = self.ask("What are some good city breaks?")
        self.assertNotEqual(c.module, MOD)


if __name__ == "__main__":
    unittest.main()
