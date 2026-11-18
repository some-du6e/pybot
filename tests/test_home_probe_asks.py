"""Home asks found by probing other aspects of the dev Home topics (pybot/knowledge/home/probe_asks.py,
task #693), in ways people ask them, and near misses that must go elsewhere. Invented messages, never dev
prompts."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeProbeAsksTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, entry, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_curtains_and_blinds(self):
        self.lands("home.decor.curtain_length", [
            "The drapes in our bedroom stop way above the floor. Is that a mistake?",
            "What length curtains should I buy for a big window?"])
        self.avoids("home.decor.curtain_length", ["How do I wash blackout curtains?",
                                                  "How long do curtains usually last?"])
        self.lands("home.safety.blind_cords", [
            "Our new place has blinds with long strings and we have a toddler. Is that dangerous?",
            "Are cordless shades really safer for kids?"])
        self.avoids("home.safety.blind_cords", ["Do dogs see shades of color or are they color blind?"])

    def test_decor_and_floors(self):
        self.lands("home.decor.rule_60_30_10", ["Can you explain the 60-30-10 color rule?"])
        self.lands("home.flooring.cost", [
            "We want hardwood in the hallway and bedrooms. How much will that run us?",
            "Roughly what does new carpeting cost for three bedrooms?"])
        self.avoids("home.flooring.cost", ["What's the cheapest way to clean my carpet?"])
        self.lands("home.small_space.studio_zones", [
            "I live in a studio flat. How do I divide the sleeping area from the living space?"])
        self.avoids("home.small_space.studio_zones", ["How do I soundproof my home recording studio?"])

    def test_storage(self):
        self.lands("home.closet.sweater_storage", [
            "Is it bad to keep knit cardigans on hangers?",
            "Where should I keep my wool jumpers over the summer?"])
        self.avoids("home.closet.sweater_storage", ["How do I wash a wool sweater without shrinking it?",
                                                    "What pants go with a chunky cardigan?"])
        self.lands("home.decor.store_holiday_decorations", [
            "Our Christmas ornaments are a mess every year. How should we pack them away?",
            "What's the best way to keep string lights from tangling when I put them away after the holidays?"])
        self.avoids("home.decor.store_holiday_decorations", ["Which store has the cheapest Christmas decorations?"])

    def test_organizer_and_teak(self):
        self.lands("home.declutter.organizer_prep", [
            "A home organizer is coming over Saturday. Should I clean up first?"])
        self.avoids("home.declutter.organizer_prep", ["How much do professional organizers charge?"])
        self.lands("home.furniture.teak_care", ["Should I oil or seal my teak garden bench?"])

    def test_appliances_and_cleaning(self):
        self.lands("home.laundry.left_in_washer", [
            "I left my clothes in the washing machine all night. Do I have to wash them again?"])
        self.avoids("home.laundry.left_in_washer", ["Can I leave jeans soaking overnight to remove a stain?"])
        self.lands("home.fridge.leaking", ["Why is there water pooling at the bottom of my fridge?"])
        self.lands("home.appliance.heat_pump_water_heater", [
            "Do hybrid water heaters actually save money compared to a regular electric tank?"])
        self.lands("home.clean.vinegar_baking_soda", [
            "Is mixing baking soda and vinegar a good way to clean a sink?"])
        self.avoids("home.clean.vinegar_baking_soda", ["How do I make a baking soda and vinegar volcano with my kids?"])

    def test_existing_entries_reach_more_wordings(self):
        self.lands("home.hazard.pool", ["We put in an above ground pool and have little kids. How do we keep them safe?"])
        self.lands("home.safety.away", ["We'll be on vacation for a week. How do I make the house look like someone's home?"])
        self.lands("home.climate.ac_not_cooling", ["Our AC runs all day but the upstairs never gets cool. Why?"])
        self.lands("technology.security.backup", ["I'm afraid of losing my photos if my phone dies. How do I back them up?"])


if __name__ == "__main__":
    unittest.main()
