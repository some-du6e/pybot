"""Garden asks (pybot/knowledge/home/garden.py, task #49) in the ways people ask them, and near misses
from school science, cooking, pets, photography and light bulbs that must stay off them. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeGardenTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith(prefix)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_watering_sun_and_soil(self):
        self.lands("home.garden.watering", [
            "We put in a vegetable garden last weekend. How often do I water it?",
            "How much water do tomato plants need in the summer?",
            "What's the best time of day for watering my flower beds?"])
        self.lands("home.garden.sun_needs", [
            "My yard is partly shaded by trees. How many hours of sun do vegetables need?",
            "Do tomatoes need full sun?"])
        self.lands("home.garden.poor_soil", [
            "Our new house has heavy clay soil. How do I make it better for a garden?",
            "Should I test my soil before planting vegetables?"])
        self.lands("home.garden.best_soil", [
            "What kind of soil should I use for a vegetable garden?",
            "I just built two raised beds. What should I fill my raised beds with?"])

    def test_beds_pots_and_herbs(self):
        self.lands("home.garden.raised_beds", [
            "Are raised garden beds worth it for a beginner?",
            "How deep should a raised bed be?"])
        self.lands("home.garden.containers", [
            "We only have a small patio. What vegetables can I grow in pots?",
            "Can I grow strawberries on my balcony?"])
        self.lands("home.garden.indoor_herbs", [
            "What herbs can I grow on my kitchen windowsill?",
            "I keep killing my basil. How do I grow herbs inside?"])
        self.lands("home.garden.easy_vegetables", [
            "It's my first time gardening. Which vegetables are easiest to grow?"])
        self.lands("home.garden.shade", [
            "What flowers grow in full shade?",
            "The side of our house is shady most of the day. What can I plant there?"])

    def test_seeds_planning_and_beds(self):
        self.lands("home.garden.seeds_indoors", [
            "When should I start pepper seeds inside?",
            "How do I get seeds to germinate under grow lights?"])
        self.lands("home.garden.planning", [
            "I want to plan a vegetable garden this year. Any tips?"])
        self.lands("home.garden.flower_bed", [
            "We're making a new flower bed by the driveway. How should I lay it out?"])
        self.lands("home.garden.bulbs", [
            "How deep do I plant daffodil bulbs?",
            "Is it too late to plant tulip bulbs in November?"])
        self.lands("home.garden.plant_tree", [
            "We'd like a shade tree for the backyard. What should we think about before planting?"])

    def test_compost_feeding_and_roses(self):
        self.lands("home.garden.compost", [
            "How do I make compost in my backyard?",
            "What can I put in a compost bin?"])
        self.lands("home.garden.fertilizer", [
            "Do I need to fertilize my tomatoes?"])
        self.lands("home.garden.roses", [
            "How do I take care of a rose bush?",
            "What's the right way to prune roses in spring?"])

    def test_wildlife_landscaping_and_mowers(self):
        self.lands("home.garden.pollinators", [
            "How do I make my garden more bee friendly?",
            "What should I plant to attract butterflies to my yard?"])
        self.lands("home.garden.deer_rabbits", [
            "Deer keep eating my hostas. How do I keep them out of the garden?",
            "Squirrels keep digging up my bulbs. How do I stop them?"])
        self.lands("home.garden.landscaping", [
            "We just bought a house with a bare yard. How do we start landscaping it?"])
        self.lands("home.garden.mower_choice", [
            "Is a battery lawn mower good enough for a small yard?"])

    def test_near_misses(self):
        self.avoids("home.garden.", [
            "I need to replace a light bulb in my kitchen. What kind of bulb should I get?",
            "How many chia seeds should I eat a day?",
            "I'm sending my girlfriend a dozen roses. What color means love?",
            "I'm learning about plants at school. How do seeds grow into plants?",
            "I'm into landscape photography. Any tips for shooting at sunset?",
            "My pet rabbit isn't eating. What should I do?",
            "How much water should I drink a day?",
            "I'm learning about bees. Why are bees important?",
            "How often should I water my succulents?",
            "How often should I water my lawn in summer?",
            "I'm painting my living room. What shade of gray is popular?",
            "What is the best way to cook fresh basil?",
            "I want to grow my small business this year. Where should I start?",
            "How do I plant-proof my house for my new cat?"])


if __name__ == "__main__":
    unittest.main()
