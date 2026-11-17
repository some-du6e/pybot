"""Choosing materials, styles and types for the home (pybot/knowledge/home/choices_more.py, task #97), the
CO and first-days trigger fixes, the stain-type answers that the general stain answer used to outrank,
and the care, repair and other-sense asks that must stay off them. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeChoicesMoreTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith("home.choose.")
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_kitchen(self):
        self.lands("home.choose.countertops", [
            "We're redoing the kitchen. Which countertop materials hold up best?",
            "What are the best countertop options for a rental kitchen?"])
        self.lands("home.choose.kitchen_sink", ["What type of kitchen sink is the most durable?"])
        self.lands("home.choose.cabinets", ["What cabinet door styles are popular right now?"])
        self.lands("home.choose.kitchen_faucet", ["Which kind of kitchen faucet should I buy?"])

    def test_living_and_bedroom(self):
        self.lands("home.choose.coffee_table_styles", ["I need a coffee table for my apartment. What styles are trendy?"])
        self.lands("home.choose.comforter", ["What's the warmest type of comforter for winter?"])
        self.lands("home.choose.mattress_topper", ["What kind of mattress topper is best for back pain?"])
        self.lands("home.choose.carpet", ["What kind of carpet is best for stairs?"])
        self.lands("home.choose.light_bulbs", ["Which light bulbs are best for a bedroom?"])
        self.lands("home.choose.space_heater", ["What type of space heater is best for a small office?"])

    def test_bathroom_and_outdoors(self):
        self.lands("home.choose.towels", ["What material is best for bath towels?"])
        self.lands("home.choose.shower_curtain", ["Should I get a fabric or vinyl shower curtain?"])
        self.lands("home.choose.driveway", ["What's the cheapest material for a new driveway?"])
        self.lands("home.choose.patio_materials", ["What's the best material for a backyard patio?"])
        self.lands("home.choose.pergola", ["Which is better for a pergola, wood or aluminum?"])
        self.lands("home.choose.hot_tub", ["Is a hot tub worth it, and what does it cost to run?"])

    def test_trigger_fixes(self):
        self.lands("home.safety.co_prevent", ["I'm concerned about carbon monoxide in our house. How do we stay safe?"])
        self.lands("home.moving.first_days", ["We just moved into a new apartment. What should we do first?"])
        self.lands("fashion.stain.grease", ["How do I get a grease stain out of my favorite shirt?"])
        self.lands("fashion.stain.grass", ["How can I get grass stains out of white pants?"])

    def test_safety_and_tough_choices(self):
        self.lands("home.hazard.warm_outlet", ["The light switch in our hallway feels hot and crackles. Is that dangerous?"])
        self.lands("home.hazard.gfci_tripping", ["Why does the GFCI in my kitchen keep tripping when I run the toaster?"])
        self.lands("home.safety.cleaners_kids", ["Where should I keep bleach so my toddler can't reach it?"])
        self.lands("home.choose.blackout", ["Street lights shine into my bedroom all night. Which blinds block the most light?"])
        self.lands("home.choose.flooring_tough", ["Which floors are best for a house with three cats?"])

    def test_near_misses_stay_off(self):
        self.avoids([
            "How do I clean my quartz countertops?",
            "My kitchen sink is clogged. What should I do?",
            "How do I fix a leaky kitchen faucet?",
            "How do I style my coffee table?",
            "How often should I wash my towels?",
            "What's the best way to wash a down comforter?",
            "When should I plant tulip bulbs?",
            "Are space heaters safe to leave on overnight?",
            "How do I clean my hot tub?",
            "Who is in the president's cabinet?",
            "How do I organize my kitchen cabinets?",
            "How do I get oil stains off my driveway?",
            "What's a good cake topper for a wedding?",
            "My phone charger gets warm when it's plugged into the outlet. Is that normal?",
            "My toddler wants to help me clean. What chores can she do?",
            "What are some good exercises I can do on the floor at home?",
            "I just moved into my first apartment and found a weird plunger-looking thing. What is it?"])


if __name__ == "__main__":
    unittest.main()
