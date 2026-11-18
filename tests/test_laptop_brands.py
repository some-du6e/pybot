"""modules/laptop_brands.py, called directly: a full Bot takes over 120 s to load under load, which fails the
gate's test step."""

import unittest

from pybot.core.types import Context
from pybot.modules.laptop_brands import MODULE
from pybot.understanding.normalize import make_turn

# Invented messages (none taken from eval data): brand-vs-brand, one brand's quality, the most reliable
# or best brand, and near misses (other devices, repairs, the companies as employers or stocks).
ROUTES = [
    ("Thinking about a new laptop. Lenovo or HP, what's the difference?", "laptop_brands.pair.lenovo_hp"),
    ("Acer vs Asus for a cheap laptop?", "laptop_brands.pair.acer_asus"),
    ("Is a Dell XPS better than a MacBook Air?", "laptop_brands.pair.dell_apple"),
    ("Are Lenovo laptops any good?", "laptop_brands.one.lenovo"),
    ("Is Asus a reliable brand for laptops?", "laptop_brands.one.asus"),
    ("What is HP known for when it comes to laptops?", "laptop_brands.known.hp"),
    ("What laptop brand lasts the longest?", "laptop_brands.rank.reliable"),
    ("Which computer brand is the most dependable?", "laptop_brands.rank.reliable"),
    ("What's the best brand of laptop to buy?", "laptop_brands.rank.best"),
    ("Which laptop brand is best for office work?", "laptop_brands.rank.use"),
]

NEAR_MISSES = [
    "Should I get a Mac or a Windows laptop?",
    "My HP laptop keeps freezing. How do I fix it?",
    "Is Dell a good company to work for?",
    "HP or Epson printer for photos?",
    "Samsung or LG TV?",
    "Is mac and cheese healthy?",
    "Which phone brand is the most reliable?",
    "How can I make my laptop last longer?",
    "My son has a Dell and I have an HP. How do I share files between them?",
    # Asks about one machine's parts, upkeep, lifespan or specs for a use are not a brand verdict.
    "Is the MacBook Air good for gaming?",
    "What's a good antivirus for my HP laptop?",
    "Is it good to leave my MacBook plugged in all the time?",
    "How long should a MacBook battery last before I replace it?",
    "Is it worth getting AppleCare for my MacBook?",
    "How long do Dell laptops usually last?",
    "Is my Lenovo laptop good enough for photo editing?",
]

STILL_ONE = [
    ("Is MSI good for gaming?", "laptop_brands.one.msi"),
    ("Does HP sell reliable laptops?", "laptop_brands.one.hp"),
    ("Is the Dell XPS worth it?", "laptop_brands.one.dell"),
]


class _Reply(object):
    def __init__(self, found):
        self.note = found[0].note if found else ""
        self.text = found[0].text if found else ""
        self.module = found[0].module if found else ""


class LaptopBrandsTest(unittest.TestCase):
    def ask(self, msg):
        return _Reply(MODULE.propose(make_turn(msg), Context(3, {}, [])))

    def test_routes(self):
        for msg, note in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, note)

    def test_brand_verdicts_kept(self):
        for msg, note in STILL_ONE:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, note)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).module, "laptop_brands")

    def test_pair_names_both_brands(self):
        reply = self.ask("Dell or HP for a new laptop?").text
        self.assertTrue(reply.startswith("Dell"))
        self.assertIn("HP for", reply)


if __name__ == "__main__":
    unittest.main()
