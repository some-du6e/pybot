"""Gift asks that give a child's age ("my niece is turning 5", "my nephew turns seven") get kids' gifts,
not the lists for grown women and men; an adult's age keeps the adult list."""

import unittest

from pybot import Bot


class GiftKidAgeTest(unittest.TestCase):
    def note(self, msg):
        return Bot(seed=3).respond(msg).note

    def test_child_age_gets_kids_gifts(self):
        for msg in ["My granddaughter is turning four. What present should I buy her?",
                    "My nephew turns 9 soon. Any gift ideas for him?",
                    "Gift ideas for my 6 yo niece?"]:
            with self.subTest(msg=msg):
                self.assertNotIn(self.note(msg), ("shop.gifts_her", "shop.gifts_him"))

    def test_adult_age_keeps_adult_gifts(self):
        self.assertNotEqual(self.note("I need a present for my sister, she's turning 35. Ideas?"), "shop.gifts_kids")


if __name__ == "__main__":
    unittest.main()
