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
        self.says("I'm thinking about taking up jogging. What's the first step?", "checkup")
        self.says("I want to start golf. What's the most important thing to do first?", "lesson")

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

    def test_cells_for_popular_sports(self):
        # CELLS in cells_everyday.py add wear, muscles and late-start cells to rows defined elsewhere.
        self.says("I just joined a tennis club. What should I wear on the court?", "tennis shoes")
        self.says("What do people wear to play golf?", "collared")
        self.says("What muscles does swimming use the most?", "lats")
        self.says("Is it too late to learn to swim at 40?", "No, ")
        self.says("I'm in my 50s. Is it too late to take up running?", "never too late")
        self.says("Am I too old to start ballet?", "No, it's never too late")
        # A child in the message makes it the age ask.
        self.says("My son is 11. Is he too old to start hockey?", "learn-to-skate")
        # A class is not a game to watch.
        self.says("What should I wear to my first boxing class?", "hand wraps")

    def test_profile_gaps(self):
        # cells_profiles.py fills popular, benefits, safety and age gaps of rows defined elsewhere.
        self.says("My nephew loves skateboarding. Is it a popular sport?", "Olympic")
        self.says("I'm thinking of trying water polo. Is it a good workout?", "eggbeater")
        self.says("Is it safe for my kids to play basketball?", "ankle")
        self.says("How young can kids start snowboarding?", "6 to 8")
        self.says("Is softball popular outside the US?", "Japan")
        self.says("What are the benefits of playing badminton?", "agility")
        self.says("Is cricket a dangerous sport?", "helmets")
        self.says("My son just started snowboarding. What injuries are most common?", "wrist")
        self.says("Is volleyball hard to learn as an adult?", "weeks")
        self.says("Is basketball an expensive sport for kids?", "$")
        self.says("What injuries do rock climbers usually get?", "finger")
        self.says("What are the rules of softball?", "underhand")

    def test_water_and_winter(self):
        self.says("We're renting kayaks at the lake tomorrow. It's our first time, any advice?", "life jacket")
        self.says("Should I buy a sit-on-top kayak as a beginner?", "stable")
        self.says("I want to try paddle boarding this summer. Is it difficult?", "first hour")
        self.says("My wife wants to learn to sail. Where should she start?", "course")
        self.says("How old do you have to be to go scuba diving?", "10")
        self.says("Where can I go snorkeling with my kids?", "Hanauma Bay")
        self.says("Our hotel offers water skiing. Any tips for my first time?", "knees bent")
        self.says("I watched curling at the Olympics. How do they score it?", "closest")
        self.says("We're going snowshoeing for the first time. Do we need special boots?", "boots")
        self.says("Our canoe keeps turning in circles. What are we doing wrong?", "J-stroke")

    def test_team_and_outdoor(self):
        self.says("My cousin plays team handball in Germany. How long is a match?", "30-minute halves")
        self.says("I'm joining a netball club. What positions are there?", "Goal Shooter")
        self.says("We play ultimate frisbee at lunch. How do you score?", "end zone")
        self.says("I want to play polo. Why is it so expensive?", "ponies")
        self.says("My dad loves Aussie rules. How does the scoring work?", "behind")
        self.says("What is hurling?", "sliotar")
        self.says("I'm booking riding lessons. What should I wear?", "helmet")
        self.says("My kids want a trampoline. Is it safe?", "one jumper")
        self.says("I want to try disc golf. What discs do I need?", "putter")
        self.says("How do you play eight ball?", "solids")

    def test_plans_in_the_context(self):
        # A bare "Any tips?" after a plan to start takes the beginner cell.
        self.says("I've been meaning to take up tennis. Any tips?", "lessons")
        self.says("I just signed up for kayaking lessons. Any advice?", "calm")
        self.says("I'm a complete beginner at golf. Any tips?", "lesson")
        self.says("I recently got into roller skating. Any suggestions?", "knees")

    def test_comparisons(self):
        c = self.ask("What's the difference between a canoe and a kayak?")
        self.assertEqual(c.note, "activity.canoe_kayak")
        c = self.ask("Is it better to run on a treadmill or outside?")
        self.assertEqual(c.note, "activity.treadmill_outdoor_running")
        c = self.ask("Should I try snorkeling or scuba diving on our trip?")
        self.assertEqual(c.note, "activity.snorkel_scuba")

    def test_near_misses(self):
        self.not_ours("My curling iron keeps burning my hair. What should I do?")
        self.not_ours("We're sailing on a cruise ship next month. What should I pack?")
        self.not_ours("I bought a new polo shirt. How do I wash it?")
        self.not_ours("We just got a swimming pool installed. How often should I clean it?")
        self.not_ours("My horse keeps biting me. What should I do?")
        self.not_ours("I'm thinking of taking up knitting. Any advice?")
        self.not_ours("What counts as a handball in soccer?")
        self.not_ours("Is my magic 8 ball accurate?")
        self.not_ours("In the long run, is it worth buying a house?")
        # A plan to learn about a sport is not a plan to start playing it.
        self.assertEqual(self.ask("I'm trying to learn the rules of cricket. Can you explain them?").note, "cricket.rules")
        self.assertEqual(self.ask("I want to learn about the history of baseball. Can you tell me?").note, "baseball.origin")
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
