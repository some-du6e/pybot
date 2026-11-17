"""Gardening as a hobby and composting (pybot/knowledge/hobbies/gardening.py and compost.py), in the ways
people ask, and near misses from time zones, fitness, kitchen pests, trees and packaging. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class GardenTestCase(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(prefix), "%r -> %s: %s" % (m, c.note, c.text[:80]))


class GardeningHobbyTest(GardenTestCase):
    def test_when_to_plant(self):
        self.lands("hobbies.garden.when_to_plant", [
            "I've just gotten into gardening. When is the best time to plant vegetables?",
            "I'm new to gardening. What time of year should I start planting my veggie patch?",
            "Is it too late to plant flowers in my garden this year?"])

    def test_pests(self):
        self.lands("hobbies.garden.pests", [
            "I'm getting into gardening. How can I control bugs without pesticides?",
            "Aphids are all over my vegetable plants. How do I get rid of them naturally?",
            "Something keeps eating the leaves in my veggie garden. Any tips for keeping pests away?"])

    def test_easy_plants_and_starting(self):
        self.lands("hobbies.garden.easy_plants", [
            "I'm a total beginner at gardening. What should I grow first?",
            "What are some plants that are hard to kill for a first-time gardener?"])
        self.lands("hobbies.garden.getting_started", [
            "I'd love to try gardening. Where should I begin?",
            "How do I get started with gardening if I've never done it?",
            "I want to start my own garden this spring. How do I start?"])

    def test_zone_time_cost_benefits(self):
        self.lands("hobbies.garden.zones", [
            "I keep seeing hardiness zones on plant tags. What do they mean?",
            "How do I find out what growing zone I'm in for my garden?"])
        self.lands("hobbies.garden.time", ["Does a vegetable garden take a lot of time?"])
        self.lands("hobbies.garden.cost", ["Can growing my own vegetables in a garden save money?"])
        self.lands("hobbies.garden.benefits", ["Is gardening good for your mental health?"])

    def test_existing_garden_entries_take_a_gardening_context(self):
        self.lands("home.garden.best_soil", ["I'm getting into gardening. What soil should I use?"])
        self.lands("home.garden.fertilizer", ["I love gardening. Which fertilizer is best?"])
        self.lands("home.garden.raised_beds", ["I've started gardening. Should I build raised beds?"])

    def test_seasons(self):
        self.lands("hobbies.garden.fall", ["I've just started gardening. What can I plant in the autumn?"])
        self.lands("hobbies.garden.winter_prep", ["How do I prepare my garden for the winter?"])
        self.lands("home.yard.winter_prep", ["How should I put my garden to bed for the winter?"])
        self.lands("hobbies.garden.winter_grow", ["Which winter vegetables can I grow in my garden?"])
        self.lands("hobbies.garden.spring", ["What should I plant in my vegetable garden this spring?"])
        self.lands("hobbies.garden.summer", ["How do I keep my garden alive in a heat wave?"])

    def test_near_misses(self):
        self.avoids("hobbies.garden", [
            "What happens to plants during winter?",
            "Why do trees lose their leaves in the fall?",
            "Why do insects eat plants?",
            "What time zone is London in?",
            "I want to start zone 2 training for my running. Any tips?",
            "How do I get rid of ants in my kitchen?",
            "When should I plant a tree in my front yard?",
            "My dog has fleas. What should I do?",
            "How do I start a business?",
            "When should I plant tulip bulbs?",
            "What's the best time to visit Japan?",
            "How do I take care of my houseplants?"])


class CompostTest(GardenTestCase):
    def test_what_goes_in_and_out(self):
        self.lands("hobbies.compost.keep_out", [
            "I've started composting. What should I never put in the pile?",
            "Which things are bad for my compost?"])
        self.lands("hobbies.compost.eggshells", ["Are egg shells okay to compost?"])
        self.lands("hobbies.compost.coffee_tea", ["Can used coffee grounds go in my compost bin?"])
        self.lands("hobbies.compost.paper", ["Is it fine to throw cardboard boxes in the compost?"])
        self.lands("hobbies.compost.meat_dairy", ["Can I compost leftover chicken bones?"])

    def test_pile_care(self):
        self.lands("hobbies.compost.how_long", [
            "How long until my compost is ready to use?",
            "How can I tell if my compost is done?",
            "Is there a way to speed up my compost pile?"])
        self.lands("hobbies.compost.turning", ["How often should I turn my compost?"])
        self.lands("hobbies.compost.smell", ["My compost pile stinks. What am I doing wrong?"])
        self.lands("hobbies.compost.pests", ["How do I keep rats out of my compost?"])
        self.lands("hobbies.compost.greens_browns", ["What's the right ratio of greens to browns for compost?"])
        self.lands("hobbies.compost.using", ["What do I do with my compost once it's finished?"])

    def test_bins_worms_and_indoors(self):
        self.lands("hobbies.compost.bins", ["Which compost bin is best for a small yard?"])
        self.lands("hobbies.compost.worms", ["How do I set up a worm bin?", "What are red wigglers?"])
        self.lands("hobbies.compost.indoors", [
            "I live in an apartment. Can I still compost?",
            "Is there a way to compost if I don't have a yard?"])

    def test_starting_a_pile_stays_with_home(self):
        self.lands("home.garden.compost", ["How do I make compost in my backyard?",
                                            "What can I put in a compost bin?"])

    def test_near_misses(self):
        self.avoids("hobbies.compost", [
            "Is compostable packaging really better for the planet?",
            "How long does it take a plastic bottle to break down?",
            "Where can I buy red worms for fishing bait?",
            "Which trash bin is best for my kitchen?"])


if __name__ == "__main__":
    unittest.main()
