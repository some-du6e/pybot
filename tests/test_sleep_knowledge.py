import unittest

from pybot import Bot


class SleepKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_nap(self):
        self.assertIn("20 minutes", self.ask("how long should a nap be?").text)

    def test_hours(self):
        self.assertIn("7 to 9", self.ask("how much sleep does an adult need").text)

    def test_bedroom_needs_sleep_context(self):
        self.assertIn("cool", self.ask("any tips for my bedroom so i sleep better?").text)
        self.assertNotIn("cool", self.ask("how should i paint my bedroom").text)


if __name__ == "__main__":
    unittest.main()
