"""List rows in pybot/knowledge/lists/home_more.py (task #49): "I'm looking for a new X. What types are
available?" and its variants for household things, plus near misses that share the nouns (Windows the OS,
sports fans, dietary iron, the Ottoman Empire, quilting, golf irons). Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeListsMoreTest(unittest.TestCase):
    def lands(self, row, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, row, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "examples" and (c.note or "").startswith(prefix)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_appliances(self):
        self.lands("home.microwaves", ["Our microwave finally died. What kinds of microwaves are out there?"])
        self.lands("home.air_conditioners", ["It's getting hot and we have no AC. What types of air conditioners can I buy?"])
        self.lands("home.water_heaters", ["We're replacing our old water heater. What are the options?"])
        self.lands("home.stoves", ["I'm remodeling my kitchen. What types of stoves are there?"])
        self.lands("home.dryers", ["I'm buying my first clothes dryer. What kinds are there?"])
        self.lands("home.coffee_makers", ["Can you recommend some good coffee makers for home?"])
        self.lands("home.air_purifiers", ["What types of air purifiers are available for a bedroom?"])
        self.lands("home.dehumidifiers", ["Our basement is damp. What kinds of dehumidifiers are there?"])
        self.lands("home.ceiling_fans", ["We're putting a fan in the bedroom ceiling. What types of ceiling fans are there?"])

    def test_furniture_and_lighting(self):
        self.lands("home.desks", ["I'm setting up a home office. What kinds of desks are there?"])
        self.lands("home.dressers", ["I'm furnishing a bedroom. What types of dressers are there?"])
        self.lands("home.cribs", ["We're expecting our first baby. What types of cribs are there?"])
        self.lands("home.bar_stools", ["We just put in a kitchen island. What kinds of bar stools should we get?"])
        self.lands("home.lamps", ["I need something for my reading chair. What types of floor lamps are there?"])
        self.lands("home.light_fixtures", ["What are some popular kinds of chandeliers for a dining room?"])

    def test_house_parts_and_fixtures(self):
        self.lands("home.garage_doors", ["We need a new garage door. What types are available?"])
        self.lands("home.siding", ["Our house needs new siding. What are my options?"])
        self.lands("home.toilets", ["I'm replacing an old toilet. What types of toilets are there?"])
        self.lands("home.shower_heads", ["What kinds of shower heads are there?"])
        self.lands("home.backsplashes", ["What are some popular backsplash options for a white kitchen?"])
        self.lands("home.wallpapers", ["I'm thinking of an accent wall. What types of wallpaper are there?"])

    def test_safety_textiles_and_outdoor(self):
        self.lands("home.smoke_alarms", ["What types of smoke detectors should I look at?"])
        self.lands("home.smart_locks", ["What kinds of smart locks are there?"])
        self.lands("home.generators", ["We lose power a lot in storms. What types of generators are there?"])
        self.lands("home.towels", ["My towels are worn out. What types of towels are the best?"])
        self.lands("home.duvets", ["I'm looking for a warmer comforter. What kinds are there?"])
        self.lands("home.fire_pits", ["We want a fire pit for the patio. What kinds are there?"])
        self.lands("home.hot_tubs", ["We're thinking about a hot tub. What types are available?"])

    def test_near_misses(self):
        self.avoids("home.", [
            "I'm learning about the Ottoman Empire. What are some famous Ottoman sultans?",
            "What types of iron supplements are there?",
            "Which golf irons are best for beginners?",
            "I'm setting up a new laptop. Which version of Windows should I get?",
            "What are the different types of generators in physics?",
            "What are some popular tile-matching games on my phone?",
            "I'm building my wardrobe for work. What are some wardrobe basics?",
            "What types of fans does a computer need?",
            "What types of quilts can I make as a beginner quilter?",
            "I'm looking for running shoes with good cushioning. Any recommendations?",
            "What are some popular kettlebell exercises?",
            "I'm looking for a new phone wallpaper. Any ideas?",
            "Can you recommend some fans of science fiction books?"])
        self.avoids("home.window_treatments", ["I'm redoing the bathroom. What types of shower curtains are there?"])


if __name__ == "__main__":
    unittest.main()
