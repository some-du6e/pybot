"""Where-to-stay cells (task #296, knowledge/travel/stay_cells.py): stay asks for places whose table
had no stay cell get the place's own neighborhoods, and "which area is the best base?", "is it better
to stay in X or Y?" and "which area should I book a hotel in?" are stay asks."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import stay_cells
from pybot.modules import travel_destinations as td

LANDS = [
    ("We're spending four days in Berlin in June. Which area should we stay in?", "germany.stay", "Mitte"),
    ("First time in Seoul next month, which area is the best base?", "korea.stay", "Myeongdong"),
    ("Any good hotels in Cape Town? We're going in March.", "south_africa.hotels", "Camps Bay"),
    ("I'm going to Istanbul for 4 days, which part of the city should I stay in?", "istanbul.stay", "Sultanahmet"),
    ("We're flying to Lima in October. Where's the safest neighborhood to stay?", "peru.stay", "Miraflores"),
    ("I'm going to Singapore for a week. Which neighborhood should I book a hotel in?", "singapore.stay",
     "Marina Bay"),
    ("Heading to New Orleans for Jazz Fest, where should we stay?", "new_orleans.stay", "French Quarter"),
    ("I'm visiting Tokyo in May. Which area is the best base for a first trip?", "tokyo.stay", "Shinjuku"),
    ("Going to New York in the fall. Is it better to stay in Midtown or Brooklyn?", "nyc.stay", "Midtown"),
]

NOT_STAY = [
    "How long should we stay in Prague?",
    "Can you book a hotel in Dubai for tonight?",
    "I love lima beans, how do I cook them?",
]


class StayCellsTest(unittest.TestCase):
    def test_stay_asks_get_the_place_cell(self):
        for msg, note, needle in LANDS:
            with self.subTest(msg=msg):
                c = Bot(seed=3).respond(msg)
                self.assertEqual(c.note, note)
                self.assertIn(needle, c.text)

    def test_near_misses_are_not_stay_cells(self):
        for msg in NOT_STAY:
            with self.subTest(msg=msg):
                c = Bot(seed=3).respond(msg)
                self.assertFalse((c.note or "").endswith(".stay"), c.note)

    def test_cells_are_clean(self):
        td._load()
        others = [m for m in td.CELL_FILES if m is not stay_cells]
        tables = dict((p["id"], p) for mod in td.TABLES for p in mod.PLACES)
        for pid, cells in stay_cells.CELLS.items():
            self.assertIn(pid, td._BY_ID)
            for aspect, text in cells.items():
                self.assertNotIn(aspect, tables[pid], "%s.%s is already in its place table" % (pid, aspect))
                self.assertLessEqual(len(text), 300, pid)
                for mod in others:
                    self.assertNotIn(aspect, mod.CELLS.get(pid, {}), "%s.%s is in two cell files" % (pid, aspect))


if __name__ == "__main__":
    unittest.main()
