"""Task #928: fashion and shopping asks after a personal sentence (knowledge/fashion/context_asks.py,
knowledge/shopping/context_asks.py). LANDS are invented messages, none from the eval sets; NEAR_MISSES
share the words but ask something else."""

import unittest

from pybot import Bot

PREFIX = ("fashion.watch.automatic_vs_quartz", "fashion.watch.vintage_repair", "fashion.care.knit_hole_repair",
          "fashion.care.stretched_knit", "fashion.wear.postpartum", "shopping.habits.impulse_general")

LANDS = [
    ("My uncle left me his old pocket watch. Is it worth repairing?", "fashion.watch.vintage_repair"),
    ("I want to buy my wife a watch for her birthday. Should I get quartz or automatic?",
     "fashion.watch.automatic_vs_quartz"),
    ("My cat snagged a hole in my wool cardigan. Can I mend it myself?", "fashion.care.knit_hole_repair"),
    ("My favorite cotton sweater got stretched out on the hanger. How do I shrink it back?",
     "fashion.care.stretched_knit"),
    ("I gave birth two months ago and none of my jeans fit. What should I wear for now?",
     "fashion.wear.postpartum"),
    ("My girlfriend does retail therapy every time work gets hard. How can she stop impulse shopping?",
     "shopping.habits.impulse_general"),
    ("Which items are actually cheaper to buy in bulk?", "food.grocery.bulk_items"),
]

NEAR_MISSES = [
    "How do I wind an automatic watch?",
    "Should I get an automatic or manual car?",
    "My grandpa's old watch, is it worth selling?",
    "Moths ate holes in my wool sweater. How do I fix them?",
    "My jeans have a hole in the knee. How do I patch it?",
    "My sweater shrank in the dryer. Can I stretch it back?",
    "When should I start wearing maternity clothes?",
    "What should I dress my newborn in for sleep?",
    "I keep impulse buying at the grocery store. How do I stop?",
    "Why do stores put candy at the checkout to make kids impulse buy?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class FashionShoppingContextAsksTest(unittest.TestCase):
    def test_unseen_phrasings_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertEqual(bad, [])

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if (c.note or "").startswith(PREFIX):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
