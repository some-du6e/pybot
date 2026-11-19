"""Food, packing and getting-around cells (task #296, knowledge/travel/trip_cells.py): those asks for
places whose table had no such cell get the place's own answer instead of the unknown-place template,
another area's tip (a nutrition plate for Istanbul's dishes, quick dinners for Miami) or nothing."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import trip_cells
from pybot.modules import travel_destinations as td

LANDS = [
    ("Going to Istanbul soon, what dishes should I not miss?", "istanbul.food", "balık ekmek"),
    ("We're visiting Prague over Easter. What traditional food should we try?", "prague.food", "svíčková"),
    ("I'm going to Miami for spring break. What should I eat there?", "miami.food", "Cuban sandwich"),
    ("We're visiting the Grand Canyon. Where can we eat near the South Rim?", "grand_canyon.food", "El Tovar"),
    ("Heading to Cape Town in December, what local dishes are worth trying?", "south_africa.food", "bobotie"),
    ("I'm traveling to South Africa next month. What should I pack?", "south_africa.packing", "Type M"),
    ("Heading to Seoul in January, what clothes should I bring?", "korea.packing", "padded coat"),
    ("I'm visiting Amsterdam in October. What should I pack?", "amsterdam.packing", "waterproof"),
    ("We're going to Disney World next month. How do we get between the parks?", "disney_world.transport",
     "Skyliner"),
    ("I'm going to Scotland next month. What's the best way to get around?", "scotland.transport",
     "West Highland"),
    ("We're visiting New Zealand for two weeks. How should we get around?", "new_zealand.transport",
     "campervan"),
    ("Planning a Croatia island-hopping trip. How do the ferries work between the islands?",
     "croatia.transport", "Jadrolinija"),
    # Craft words name the crafts aspect; crowd asks are best-time asks; "back from" is a trip cue.
    ("Where can I buy a good rug in Marrakech?", "morocco.crafts", "Beni Ourain"),
    ("We're spending two weeks in Mexico. What handmade crafts are worth buying?", "mexico.crafts", "Talavera"),
    ("Where can I buy real Japanese pottery in Kyoto?", "kyoto.crafts", "Kiyomizu"),
    ("Is Rome crowded in August? We're thinking of going then.", "rome.best_time", "crowds"),
    ("What can I bring back from Paris that isn't a keychain?", "paris.souvenirs", "macarons"),
]

NOT_BEST_TIME = [
    "Is the Tokyo subway crowded during rush hour?",
    "Is the beach in Bali crowded on weekends?",
]

# Moving there is not a trip: no packing list for a relocation (a winter wardrobe answer wins).
NOT_TRIP = [
    "I'm moving from Florida to Chicago this fall. What winter clothes do I actually need?",
    "We're moving from Texas to Seoul next month. What should we pack?",
]


class TripCellsTest(unittest.TestCase):
    def test_asks_get_the_place_cell(self):
        for msg, note, needle in LANDS:
            with self.subTest(msg=msg):
                c = Bot(seed=4).respond(msg)
                self.assertEqual(c.note, note)
                self.assertIn(needle, c.text)

    def test_crowds_without_a_season_are_not_best_time(self):
        for msg in NOT_BEST_TIME:
            with self.subTest(msg=msg):
                c = Bot(seed=4).respond(msg)
                self.assertFalse((c.note or "").endswith(".best_time"), c.note)

    def test_a_move_is_not_a_trip(self):
        for msg in NOT_TRIP:
            with self.subTest(msg=msg):
                c = Bot(seed=4).respond(msg)
                self.assertFalse((c.note or "").endswith(".packing"), c.note)

    def test_cells_are_clean(self):
        td._load()
        others = [m for m in td.CELL_FILES if m is not trip_cells]
        tables = dict((p["id"], p) for mod in td.TABLES for p in mod.PLACES)
        for pid, cells in trip_cells.CELLS.items():
            self.assertIn(pid, td._BY_ID)
            for aspect, text in cells.items():
                self.assertNotIn(aspect, tables[pid], "%s.%s is already in its place table" % (pid, aspect))
                self.assertLessEqual(len(text), 300, pid)
                for mod in others:
                    self.assertNotIn(aspect, mod.CELLS.get(pid, {}), "%s.%s is in two cell files" % (pid, aspect))


if __name__ == "__main__":
    unittest.main()
