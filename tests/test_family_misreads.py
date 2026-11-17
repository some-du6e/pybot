"""Family asks that used to get the wrong topic: an oldest child asking about their load (not how to teach
kids responsibility), babysitting a niece or nephew (not childcare options), graduation traditions (not
party planning) and a holiday dinner for a big family (not a vacation)."""

import unittest

from pybot import Bot


class FamilyMisreadsTest(unittest.TestCase):
    def note(self, msg):
        return Bot(seed=5).respond(msg).note

    def test_routes(self):
        for msg, entry in [
            ("As the eldest in my family, I always have more responsibilities than my siblings. Is that common?",
             "family.birth_order.oldest"),
            ("I'm looking after my grandkids all weekend. Any ideas to keep them busy?",
             "family.babysitting_relative"),
            ("My cousin graduates from college next month. What are the usual graduation customs?",
             "education.graduation.traditions"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(self.note(msg), entry)

    def test_near_misses(self):
        self.assertEqual(self.note("How can I teach my daughter more responsibility?"), "family.parenting.responsibility")
        self.assertNotEqual(self.note("Our whole family is hosting Christmas dinner for everyone. Any tips?"),
                            "family.vacation.everyone")
        self.assertNotEqual(self.note("Why do graduates move the tassel?"), "education.graduation.traditions")


if __name__ == "__main__":
    unittest.main()
