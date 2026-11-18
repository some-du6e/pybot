"""Wrong-sense words (#752): bulk buying is not bulking up, "our planet" is the Earth, a relaxed fit
is not stress, photo and sleep lighting are not a room's lights, "in shape" is not geometry and
hitting a plateau is not a landform. Each sense also gets the entry for what the ask really means
(compost scraps, plant stems, fit names, bulk storage, the Rosetta Stone). Messages are invented."""

import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding.normalize import make_turn


def _fallback():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def topic_id(msg):
    t = _fallback().topic(make_turn(msg))
    return t.id if t else None


def note(msg):
    return Bot(seed=0).respond(msg).note or ""


class OtherSenseTopicTest(unittest.TestCase):
    # (message, the usual-sense fallback topic it must not get)
    CASES = [
        ("We buy paper towels in bulk. Where should we keep the extras?", "fitness.muscle"),
        ("Is it cheaper to order cleaning supplies in bulk online?", "fitness.muscle"),
        ("Does planting trees really help our planet that much?", "school.solar_system"),
        ("Is plastic in the ocean bad for the planet?", "school.solar_system"),
        ("Are relaxed fit chinos okay for a job interview?", "health.stress"),
        ("Any tips on photo lighting when I shoot with my phone at a wedding?", "home.lighting"),
        ("Is it hard to start lighting a campfire with wet wood?", "home.lighting"),
        ("My dog is out of shape. How much should we walk each day?", "school.shapes"),
        ("My running times hit a plateau. What should I change?", "school.landforms"),
    ]

    def test_other_senses_do_not_pick_the_usual_topic(self):
        for msg, bad in self.CASES:
            with self.subTest(msg=msg):
                self.assertNotEqual(topic_id(msg), bad)


class UsualSenseTopicTest(unittest.TestCase):
    CASES = [
        ("How do I bulk up and gain muscle fast?", "fitness.muscle"),
        ("Which planet is the hottest in the solar system?", "school.solar_system"),
        ("What shape has eight sides?", "school.shapes"),
    ]

    def test_usual_senses_still_reach_their_topic(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(topic_id(msg), want)


_SCRAPS = ("hobbies.compost.what_goes_in", "home.garden.compost")


class RealSenseEntryTest(unittest.TestCase):
    # (message, the entries that answer what it really asks)
    CASES = [
        ("What kinds of food scraps are good to compost?", _SCRAPS),
        ("Which food scraps can go in my compost pile?", _SCRAPS),
        ("What can I throw in a backyard compost bin besides leaves?", _SCRAPS),
        ("Is fish good for compost?", ("hobbies.compost.meat_dairy",)),
        ("What part of a tree holds it up and gives it its shape?", ("school.plants.stem_support",)),
        ("What's the difference between relaxed fit and straight fit jeans?",
         ("fashion.fit.cut_names", "clothes.jean_fits", "fashion.relaxed_regular_fit")),
        ("Is a regular fit or a slim fit hoodie better for layering?", ("fashion.fit.cut_names",)),
        ("Any advice for storing all my bulk buys from Sam's Club?", ("shopping.bulk.storage_mixed",)),
        ("Which stores are best for buying in bulk without a membership?", ("shopping.bulk.where_to_buy",)),
        ("What light is best for portraits outside?", ("hobbies.photo.best_light",)),
        ("Underwater lighting is tricky for snorkel photos. Any tips?", ("hobbies.photo.underwater_light",)),
        ("What lighting is good in the bedroom if I want to sleep better?", ("sleep.lighting.before_bed",)),
        ("Where can I read more about the Rosetta Stone?", ("school.history.rosetta_stone_more",)),
    ]

    def test_real_sense_gets_its_entry(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertIn(note(msg), want)


class NearMissTest(unittest.TestCase):
    CASES = [
        ("How long does cooked chicken keep in the fridge?", "cooking.tips.fridge_life"),
        ("Do I need a special bin to start composting?", "hobbies.compost.bins"),
        ("Is Rosetta Stone worth the subscription for Spanish?", "education.verdict.rosetta_stone"),
    ]

    def test_near_misses_keep_their_entry(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


if __name__ == "__main__":
    unittest.main()
