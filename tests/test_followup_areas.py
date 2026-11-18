"""Areas of replies for the follow-up layer (pybot/memory/followup.py): subject-named modules
count in their subject's area, wrapper modules count in none, and a fallback tip in the
conversation's area gives way to a sharper answer from that area. Stub modules stand in for
the registry, as in test_followup_context."""

import unittest
from unittest import mock

from pybot.core import router
from pybot.core.bot import Bot
from pybot.core.types import Candidate
from pybot.memory import followup
from pybot.modules.conversation import MODULE

BARE = "Could you tell me a bit more about what you're looking for?"


def areas(module, note):
    return followup.areas(Candidate("x", 0.5, module, note))


class Stub(object):
    """Proposes each (words, text, score, note) whose words are all in the message."""
    priority = 0

    def __init__(self, name, rules):
        self.name = name
        self.rules = rules

    def propose(self, turn, ctx):
        return [Candidate(text, score, self.name, note)
                for words, text, score, note in self.rules if set(words) <= turn.wordset]


DEVICES = Stub("devices", [
    (("laptop",), "Popular laptops are the MacBook Air and Dell XPS.", 0.74, "laptop.popular"),
])
BRANDS = Stub("laptop_brands", [
    (("laptop", "reliable"), "The most reliable laptop brands are Apple and Lenovo's ThinkPad line.", 0.8,
     "laptop_brands.rank.reliable"),
])
CARS = Stub("cars", [
    (("reliable",), "Toyota and Honda top car reliability rankings.", 0.69, "transport.car.reliable"),
])
SKI = Stub("knowledge", [
    (("ski", "wax"), "An all-temperature wax suits most days; rub it on and scrape it smooth.", 0.75,
     "fitness.skiing.wax"),
    (("ski", "trip"), "For a first ski trip, book a group lesson and rent your boots at the resort.", 0.7,
     "fitness.skiing.first_trip"),
    (("ski", "jacket"), "Pick a waterproof ski jacket with a powder skirt.", 0.5, "fitness.skiing.jacket"),
])
TIPS = Stub("fallback", [
    (("wax",), "Warm up before any sport and build up slowly.", 0.05, "sports.general"),
    (("jacket",), "Warm up before any sport and build up slowly.", 0.05, "sports.general"),
    ((), BARE, 0.01, ""),
])


def play(mods, *messages):
    with mock.patch.object(router, "modules_for", lambda turn: mods + [MODULE]):
        b = Bot(0)
        return [b.respond(m) for m in messages]


class Areas(unittest.TestCase):

    def test_subject_named_modules_share_their_area(self):
        self.assertIn("tech", areas("laptop_brands", "laptop_brands.rank.best"))
        self.assertIn("tech", areas("devices", "phone.popular"))
        self.assertIn("tech", areas("knowledge", "technology.laptops.buying"))
        self.assertIn("pets", areas("pet_species", "pet_species.hamster"))
        self.assertIn("fitness", areas("sports_injuries", "sports_injuries.ankle"))
        self.assertIn("food", areas("cook_items", "rice.ratio"))

    def test_wrappers_are_no_area(self):
        work = areas("no_repeat", "no_repeat|work.balance")
        trip = areas("no_repeat", "no_repeat|travel.packing")
        self.assertEqual(work, frozenset(["work"]))
        self.assertFalse(work & trip)
        self.assertEqual(areas("relayed_ask", "fallback|weather.rain"), frozenset(["weather"]))
        self.assertFalse(areas("trends", "colors.overall") & areas("trends", "fashion.jeans"))
        self.assertEqual(areas("glossary", "glossary.pair"), frozenset())   # no term, no table

    def test_unknown_subjects_stay_as_they_are(self):
        self.assertEqual(areas("travel_destinations", "lisbon.food"),
                         frozenset(["travel_destinations", "travel", "lisbon"]))


class Replies(unittest.TestCase):

    def test_brand_module_counts_as_the_laptop_talk(self):
        r = play([DEVICES, BRANDS, CARS], "My laptop keeps freezing, is it time for a new one?",
                 "Which brands are the most reliable?")
        self.assertIn("ThinkPad", r[1].text)

    def test_area_tip_gives_way_to_a_sharper_answer(self):
        r = play([SKI, TIPS], "I'm planning my first ski trip.", "Which wax works best?")
        self.assertEqual(r[1].module, "conversation")
        self.assertIn("wax", r[1].text)

    def test_tip_from_a_new_area_gives_way_to_a_sharper_answer(self):
        snow = Stub("knowledge", [
            (("snow",), "Heavy snow is likely in the mountains on Saturday.", 0.7, "weather.snow.forecast"),
            (("snow", "boots"), "For snow, bring insulated waterproof boots with deep tread.", 0.8,
             "fashion.winter.boots"),
        ])
        tips = Stub("fallback", [(("boots",), "Pick shoes you can walk in all day.", 0.05, "fashion.shoes"),
                                 ((), BARE, 0.01, "")])
        r = play([snow, tips], "Will there be snow in the mountains this weekend?", "Which boots should I bring?")
        self.assertIn("waterproof", r[1].text)

    def test_area_tip_stays_when_the_answer_is_not_confident(self):
        r = play([SKI, TIPS], "I'm planning my first ski trip.", "Do I need a special jacket?")
        self.assertEqual(r[1].text, "Warm up before any sport and build up slowly.")


if __name__ == "__main__":
    unittest.main()
