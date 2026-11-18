"""Where to buy or find things where.py has no row for, as first messages and as second questions
(task #751): home gym gear, patio furniture, pet gear, brushes by kind, seashells, cleaning brands,
and tutorials or patterns for the hobby the conversation is about. Messages are written fresh, not
taken from the eval sets."""

import unittest

from pybot import Bot


def chat(*msgs):
    bot = Bot(seed=3)
    out = None
    for m in msgs:
        out = bot.respond(m)
    return out


class WhereMoreTest(unittest.TestCase):
    def check(self, cases):
        for msgs, note, want in cases:
            with self.subTest(msg=msgs[-1]):
                r = chat(*msgs)
                self.assertEqual(r.note, note)
                self.assertIn(want, r.text)

    def test_items(self):
        self.check([
            (("Where would I get a kettlebell?",), "fitness.where.gym_gear", "carry kettlebells"),
            (("My calves are tight after long runs.", "Where can you buy a foam roller?"), "fitness.where.gym_gear",
             "foam rollers"),
            (("Where should I buy a patio set for a small balcony?",), "home.where.patio_furniture", "Wayfair"),
            (("Where do I buy a leash for a big dog?",), "pets.where.gear", "leashes"),
            (("Where can I find a carrier for my cat?",), "pets.where.gear_ambiguous", "carriers"),
            (("Where can I get sand dollars for a craft project?",), "hobbies.where.natural_crafts", "seashells"),
            (("Where can I buy pine cones for a wreath?",), "hobbies.where.natural_crafts", "pine cones"),
            (("Where could I buy Mrs. Meyer's hand soap?",), "home.where.cleaning_brands", "Target"),
        ])

    def test_brushes_by_kind(self):
        self.check([
            (("My golden retriever sheds everywhere.", "Where can I buy a decent brush?"),
             "shopping.where_more.brushes", "Petco"),
            (("I'm starting acrylic painting.", "Where do you buy good brushes?"), "shopping.where_more.brushes",
             "Blick"),
            (("Where can I buy a brush for curly hair?",), "shopping.where_more.brushes", "Wet Brush"),
        ])

    def test_tutorials_for_the_hobby(self):
        self.check([
            (("I want to learn to knit this winter.", "Where can I find easy patterns?"), "hobbies.where.tutorials",
             "Ravelry"),
            (("I'm thinking about quilting as a hobby.", "Are there any good websites with tutorials?"),
             "hobbies.where.tutorials", "Missouri Star"),
            (("Where can I find woodworking plans for a bookshelf?",), "hobbies.where.tutorials", "Ana White"),
            (("I'd love to upcycle thrift store furniture.", "Where do I look for inspiration?"),
             "hobbies.where.tutorials", "Pinterest"),
        ])

    def test_near_misses(self):
        for msgs, bad in [
            (("Where can I find tutorials for Excel?",), "hobbies.where.tutorials"),
            (("Where can I find patterns in the weather?",), "hobbies.where.tutorials"),
            (("I'm painting my living room.", "Where can I find tutorials?"), "hobbies.where.tutorials"),
            (("Where can I buy a crate?",), "pets.where.gear_ambiguous"),
            (("Where can I buy a toothbrush?",), "shopping.where_more.brushes"),
            (("What is the best foam roller?",), "fitness.where.gym_gear"),
        ]:
            with self.subTest(msg=msgs[-1]):
                self.assertNotEqual(chat(*msgs).note, bad)


if __name__ == "__main__":
    unittest.main()
