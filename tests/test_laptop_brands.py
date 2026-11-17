import unittest

from pybot import Bot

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
]


class LaptopBrandsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, note in ROUTES:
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
