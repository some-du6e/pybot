"""Souvenir asks about places whose region tables had no souvenir cell get one of their own."""

import unittest

from pybot import Bot

ASKS = [
    ("We're flying to Munich next month. What souvenirs should I pick up?", "germany.souvenirs"),
    ("Any good gifts to bring home from Beijing?", "china.souvenirs"),
    ("I'm going to Hanoi soon. What are some popular souvenirs?", "vietnam.souvenirs"),
    ("What should I buy in Cape Town to take back for my family?", "south_africa.souvenirs"),
    ("Heading to Zurich, what are the best souvenirs to buy?", "switzerland.souvenirs"),
    ("I'm visiting New Orleans. Any souvenir ideas?", "new_orleans.souvenirs"),
]


class SouvenirCellsTest(unittest.TestCase):
    def test_souvenir_asks(self):
        for msg, note in ASKS:
            c = Bot(seed=0).respond(msg)
            self.assertEqual((c.module, c.note), ("travel_destinations", note), msg)


if __name__ == "__main__":
    unittest.main()
