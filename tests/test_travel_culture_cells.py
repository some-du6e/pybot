"""Culture cells (task #606 batch 3, knowledge/travel/culture_cells.py): culture asks for places whose
table had no culture cell now get the place's own answer instead of the unknown-place template."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import culture_cells
from pybot.modules import travel_destinations as td

LANDS = [
    ("We're going to Peru in July. How can we experience the local culture?", "peru.culture", "Quechua"),
    ("Any tips for immersing myself in the culture in Vietnam?", "vietnam.culture", "Hoi An"),
    ("What traditional experiences should I try in Istanbul?", "istanbul.culture", "hammam"),
    ("I'm spending a week in Lisbon. What cultural things should I do?", "portugal.culture", "fado"),
    ("How can I experience local life in New Orleans?", "new_orleans.culture", "second line"),
    ("We're heading to Morocco in April. How can we really experience the culture?", "morocco.culture",
     "riad"),
]


class CultureCellsTest(unittest.TestCase):
    def test_culture_asks_get_the_place_cell(self):
        for msg, note, needle in LANDS:
            with self.subTest(msg=msg):
                c = Bot(seed=2).respond(msg)
                self.assertEqual(c.note, note)
                self.assertIn(needle, c.text)

    def test_cells_are_clean(self):
        td._load()
        others = [m for m in td.CELL_FILES if m is not culture_cells]
        for pid, cells in culture_cells.CELLS.items():
            self.assertIn(pid, td._BY_ID)
            for aspect, text in cells.items():
                self.assertLessEqual(len(text), 300, pid)
                for mod in others:
                    self.assertNotIn(aspect, mod.CELLS.get(pid, {}), "%s.%s is in two cell files" % (pid, aspect))


if __name__ == "__main__":
    unittest.main()
