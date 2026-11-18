"""Shapes, big numbers, measuring without tools and time (pybot/knowledge/school/shapes_aspects.py,
numbers_time_aspects.py), asked plainly and inside a story, and near misses that must not land on
them. Messages are invented."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SchoolShapesNumbersTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefixes, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith(prefixes)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_shapes_in_buildings(self):
        self.lands("school.shapes.buildings_common", ["Why are most buildings shaped like rectangles?",
                                                       "What shape do architects use most for houses?"])
        self.lands("school.shapes.arches", ["How do stone arches hold up so much weight?",
                                             "We toured a Roman bridge today. Why did they build arches?"])
        self.lands("school.shapes.triangles", ["Why do engineers put triangles in roof trusses?",
                                                "What makes triangles the strongest shape for bridges?"])
        self.lands("school.shapes.domes", ["Why are domes such a strong shape for buildings?"])

    def test_shapes_in_art(self):
        self.lands("school.shapes.organic", ["What are organic shapes in art?"])
        self.lands("school.shapes.shape_vs_form", ["What's the difference between shape and form in drawing?"])
        self.lands("school.shapes.negative_space", ["My art teacher keeps talking about negative space. What is it?"])
        self.lands("school.shapes.which_tessellate", ["Can circles tessellate?",
                                                       "Which regular polygons tessellate on their own?"])
        self.lands("school.shapes.escher", ["Who was M.C. Escher and why is he famous?"])

    def test_numbers(self):
        self.lands("school.numbers.big_seconds", ["How long is a billion seconds?",
                                                   "How many days are in a million seconds?"])
        self.lands("school.numbers.count_that_high", ["How long would it take to count to a billion?"])
        self.lands("school.numbers.infinity", ["Is infinity a real number?"])
        self.lands("school.numbers.prime_uses", ["What are prime numbers used for in real life?"])
        self.lands("school.math.one_prime", ["My son says 1 is not a prime number. Is that right?",
                                              "Why doesn't 1 count as a prime number?"])

    def test_primes_module(self):
        for msg, start in [("Is 51 a prime number?", "No, 51 isn't prime: 51 = 3 x 17."),
                           ("is 97 prime or not?", "Yes, 97 is prime"),
                           ("My daughter's worksheet asks whether 91 is a prime number. Is it?", "No, 91 isn't prime"),
                           ("Is 2 prime?", "Yes, 2 is prime"),
                           ("Is 57 composite?", "Yes, 57 is composite"),
                           ("What are the prime factors of 84?", "84 = 2 x 2 x 3 x 7"),
                           ("List the prime numbers up to 30.", "The prime numbers up to 30 are 2, 3, 5, 7"),
                           ("What are the first 5 prime numbers?", "The first 5 prime numbers are 2, 3, 5, 7 and 11.")]:
            c = ask(msg)
            self.assertEqual(c.module, "primes", "%r -> %s: %s" % (msg, c.module, c.text[:80]))
            self.assertTrue(c.text.startswith(start), "%r -> %s" % (msg, c.text[:80]))
        for msg in ["We watch TV at prime time with our 3 kids.", "Is a 2 bedroom in a prime location worth it?",
                    "I have 7 kids. Is Prime membership worth it?", "What is a prime number?"]:
            self.assertNotEqual(ask(msg).module, "primes", msg)

    def test_measuring(self):
        self.lands("school.measure.spoon_by_hand", [
            "I don't have measuring spoons. How can I eyeball a tablespoon of sugar?"])
        self.lands("school.measure.length_by_hand", ["How can I measure an inch without a ruler?"])
        self.lands("school.measure.precise_or_accurate", [
            "My thermometer always reads 2 degrees high but gives the same number every time. Is it accurate?"])

    def test_time(self):
        self.lands("school.time.dilation", ["Is it true astronauts age slower in space?",
                                             "Does time pass differently for astronauts?"])
        self.lands("school.time.travel", ["Is time travel actually possible?"])

    def test_near_misses(self):
        mine = ("school.shapes.buildings_common", "school.shapes.arches", "school.shapes.triangles",
                "school.shapes.domes", "school.shapes.which_tessellate", "school.numbers.infinity",
                "school.measure.spoon_by_hand", "school.measure.precise_or_accurate", "school.time.dilation",
                "school.time.travel")
        self.avoids(mine, [
            "My doctor says I have fallen arches. What shoes should I wear?",
            "How do I get back in shape after having a baby?",
            "What shape cake pan should I use for a birthday cake?",
            "What tile shapes look best in a small bathroom?",
            "We just got an infinity pool. How do we keep it clean?",
            "Any good time travel movies to watch tonight?",
            "How many teaspoons are in a tablespoon?",
            "What's the difference between accuracy and precision?",
            "My kids grow up so fast. Why does time seem to go faster as you get older?",
            "Where can I buy a camping dome tent?"])


if __name__ == "__main__":
    unittest.main()
