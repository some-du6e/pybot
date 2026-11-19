"""Task #928: home asks after a personal sentence (knowledge/home/context_asks.py), plus the two
sense fixes: wall "outlets" are not outlet stores, and curtains that "block the most light" are not
internet censorship. LANDS are invented messages, none from the eval sets; NEAR_MISSES share the
words but ask something else."""

import unittest

from pybot import Bot

PREFIX = ("home.safety.outlet_covers", "home.security.camera_picks", "home.electrical.old_wiring",
          "home.clean.pet_safe_cleaners", "home.decor.gray_walls", "home.clean.marker_on_wood",
          "home.water.chlorine_taste")

LANDS = [
    ("My niece just started crawling and visits a lot. Which outlet covers should I get?",
     "home.safety.outlet_covers"),
    ("Are plug-in outlet caps safe for toddlers?", "home.safety.outlet_covers"),
    ("My dad lives by himself two hours away. Which security camera is easiest to set up for him?",
     "home.security.camera_picks"),
    ("Our house still has the original 1950s wiring. Is it dangerous?", "home.electrical.old_wiring"),
    ("I have two dogs that lick the floor. Is it okay to mop with vinegar?", "home.clean.pet_safe_cleaners"),
    ("What cleaning products are safe to use around cats?", "home.clean.pet_safe_cleaners"),
    ("We just painted the living room grey. What accent colors go with grey walls?", "home.decor.gray_walls"),
    ("My son wrote his name on the dining table in Sharpie. How do I remove it?", "home.clean.marker_on_wood"),
    ("Our water suddenly smells like chlorine. Is it still safe to drink?", "home.water.chlorine_taste"),
    ("What curtains block the most light?", "home.choose.blackout"),
    ("Which country blocks the most websites?", "technology.web_basics.censorship_countries"),
]

NEAR_MISSES = [
    "Is there an outlet mall near me?",
    "My outlet is warm and sparking. Is that dangerous?",
    "Where should I put security cameras around my house?",
    "How much does it cost to rewire a house?",
    "How do I get Sharpie off my shirt?",
    "Is it safe to swim in a chlorine pool every day?",
    "What colors go with gray pants?",
    "Is vinegar safe for my dog to eat?",
    "How do I get crayon off the wall?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeContextAsksTest(unittest.TestCase):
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
