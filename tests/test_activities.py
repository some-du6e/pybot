"""Activity rows in pybot/knowledge/sports/ (task #77): exercise, dance, water and winter
activities, with the wear, muscles and first-time aspects. tests/probes_activities.py holds more."""

import unittest

from pybot import Bot

MOD = "sports"


class ActivitiesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=5).respond(msg)

    def says(self, msg, *needles):
        c = self.ask(msg)
        self.assertEqual(c.module, MOD, "%s -> %s %s" % (msg, c.module, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_ours(self, msg):
        c = self.ask(msg)
        self.assertNotEqual(c.module, MOD, "%s -> %s" % (msg, c.text[:80]))

    def test_running(self):
        self.says("I've just taken up jogging. How do I breathe properly when I run?", "belly")
        self.says("I'm a new runner and my knees hurt after my runs. Is running bad for your knees?", "arthritis")
        self.says("What are good running shoes for a beginner?", "fitted")
        self.says("I want to run a 5K someday. How do I start running if I've never done it?", "Couch to 5K")
        self.says("How do I get rid of a side stitch when I'm jogging?", "stitch")
        self.says("I'm a runner and I keep getting tired so quickly. How do I build my endurance?", "easy")
        self.says("I started running last month. What should I eat before a run?", "banana")
        self.says("I'm a beginner runner. What's the right way to land, on my heels or toes?", "under your hips")
        self.says("I go running every morning. What should I wear when it's cold out?", "layers")

    def test_hiking(self):
        self.says("My friends invited me on a day hike. What should I pack?", "ten essentials")
        self.says("I'm new to hiking. Do I need proper hiking boots?", "trail runners")
        self.says("I'm getting into hiking. How do I stay safe on the trail?", "route")
        self.says("I'm planning my first hike with my kids. Any tips?", "trail")

    def test_mind_body_and_strength(self):
        self.says("My mom is 70. Would tai chi be good for her?", "balance")
        self.says("Where does tai chi come from?", "Chen")
        self.says("Who invented Pilates?", "Joseph Pilates")
        self.says("I'm new to Pilates. Is a reformer class okay for beginners?", "springs")
        self.says("I'm thinking of trying powerlifting. What are the lifts?", "deadlift")
        self.says("My gym offers Zumba classes. What should I wear?", "pivot")

    def test_dance(self):
        self.says("I'm 42. Am I too old to start ballet?", "never too late")
        self.says("I signed up for salsa lessons. How long until I can actually dance at a club?", "months")
        self.says("Is dancing a good way to stay in shape?", "calories")
        self.says("My son wants to take hip hop classes. What should he wear?", "sneakers")
        self.says("We want to learn ballroom dancing before our wedding. Which dance should we learn first?", "foxtrot")
        self.says("My daughter is starting tap dance. What do we need to buy?", "tap shoes")
        self.says("Who are some famous ballet dancers?", "Baryshnikov")

    def test_new_aspects(self):
        # "Is it hard?" and "how long to get a black belt" no longer fall through.
        self.says("I'm curious about tai chi. Is it hard?", "weeks")
        self.says("How long does it take to get a black belt in karate?", "years")
        self.says("I just started kickboxing. What gear do I need?", "gloves")
        self.says("What muscles does running work?", "glutes")

    def test_near_misses(self):
        self.not_ours("I'm running a business from home. How do I stay productive?")
        self.not_ours("I'm swimming in debt. Where do I start?")
        self.not_ours("We need to rent a golf cart for the wedding. Any tips?")
        self.not_ours("My laptop keeps running slow. What can I do?")
        self.not_ours("There was a price hike on my rent. What can I do?")
        self.not_ours("We're taking the kids to see The Nutcracker ballet. What should we wear?")
        self.not_ours("I'm going dancing with friends on Saturday night. What should I wear?")
        self.not_ours("I'm running late for work every day. How can I fix that?")


if __name__ == "__main__":
    unittest.main()
