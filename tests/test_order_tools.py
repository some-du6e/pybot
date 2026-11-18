"""Order tools (knowledge/shopping/order_tools.py): price trackers for an item someone is watching,
lockers and pickup points, and holding or redirecting a parcel when nobody is home; sale checks,
gym lockers, missing parcels and gas prices stay with their own answers."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("Is there a website that tracks the price of a camera so I know when it drops?",
     "shopping.order_tools.price_notify"),
    ("How do I set up a price alert for headphones on Amazon?", "shopping.order_tools.price_alert"),
    ("Can an app tell me when my sneakers go on sale?", "shopping.order_tools.price_notify"),
    ("Can I send my order to an Amazon locker instead of my flat?", "shopping.order_tools.locker_pickup"),
    ("I'll be away when my parcel arrives next week. Can they hold it?", "shopping.order_tools.hold_redirect"),
    ("Can my parcel be redirected to my office this week?", "shopping.order_tools.hold_redirect"),
]

MISSES = [
    "Is this Black Friday price drop a real deal?",
    "How do I open the lock on my gym locker?",
    "My parcel says delivered but it's not here. What now?",
    "Will gas prices drop next month?",
    "How do I get to my work faster in the morning?",
]


def note(msg):
    return Bot(1).respond(msg).note or ""


class OrderToolTests(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("shopping.order_tools."), note(msg))


if __name__ == "__main__":
    unittest.main()
