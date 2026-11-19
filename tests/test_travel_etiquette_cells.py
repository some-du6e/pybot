"""Etiquette cells (task #296, knowledge/travel/etiquette_cells.py): "what's rude", "customs so I don't
offend anyone" asks for places whose table had no etiquette cell get how to behave there, instead of
the culture cell's things to do or the unknown-place template."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import etiquette_cells
from pybot.modules import travel_destinations as td

LANDS = [
    ("I'm visiting Peru soon. Are there any customs I should know so I don't offend anyone?", "peru.etiquette",
     "buenos días"),
    ("We're going to Zurich in the spring. Anything considered rude in Switzerland?", "switzerland.etiquette",
     "on time"),
    ("First trip to Cairo next month, what etiquette should I know?", "egypt.etiquette", "right hand"),
    ("Heading to Lisbon in June. Any local manners I should be aware of?", "portugal.etiquette", "bom dia"),
    ("We're staying on a local island in the Maldives. What customs should we respect?", "maldives.etiquette",
     "bikini beach"),
]


class EtiquetteCellsTest(unittest.TestCase):
    def test_etiquette_asks_get_the_place_cell(self):
        for msg, note, needle in LANDS:
            with self.subTest(msg=msg):
                c = Bot(seed=5).respond(msg)
                self.assertEqual(c.note, note)
                self.assertIn(needle, c.text)

    def test_cells_are_clean(self):
        td._load()
        others = [m for m in td.CELL_FILES if m is not etiquette_cells]
        tables = dict((p["id"], p) for mod in td.TABLES for p in mod.PLACES)
        for pid, cells in etiquette_cells.CELLS.items():
            self.assertIn(pid, td._BY_ID)
            for aspect, text in cells.items():
                self.assertNotIn(aspect, tables[pid], "%s.%s is already in its place table" % (pid, aspect))
                self.assertLessEqual(len(text), 300, pid)
                for mod in others:
                    self.assertNotIn(aspect, mod.CELLS.get(pid, {}), "%s.%s is in two cell files" % (pid, aspect))


if __name__ == "__main__":
    unittest.main()
