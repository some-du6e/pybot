"""Gear care, lessons, women's greatest players, adaptive sports and single asks no aspect held
(pybot/knowledge/sports/gear_care.py, athletes_women.py, adaptive.py)."""

import unittest

from pybot import Bot


class SportsGearTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=11).respond(msg)

    def says(self, msg, note, *needles, module="sports"):
        c = self.ask(msg)
        self.assertEqual((c.module, c.note), (module, note), "%s -> %s" % (msg, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_note(self, msg, note):
        c = self.ask(msg)
        self.assertNotEqual(c.note, note, "%s -> %s" % (msg, c.text[:80]))

    def test_gear_care(self):
        self.says("When should I get new running shoes?", "running.maintenance", "300 to 500 miles")
        self.says("I play tennis three times a week. How often do I need to restring?", "tennis.maintenance",
                  "times a year")
        self.says("How often do hockey players sharpen their skates?", "hockey.maintenance", "10 to 15 hours")
        self.says("I'm a road cyclist. What's the best way to clean my chain?", "cycling.maintenance", "lube")
        self.says("How do I look after my new baseball glove?", "baseball.maintenance", "glove oil")
        self.says("How long do football helmets last?", "american_football.maintenance", "10 years")
        self.says("How often should I wash my volleyball knee pads?", "generic.maintenance", "air-dry")

    def test_gear_care_near_misses(self):
        self.not_note("How often should I wash my hair after swimming?", "swimming.maintenance")
        self.not_note("Is there a store that sells bikes near me?", "cycling.maintenance")
        self.says("How often are the Winter Olympics held?", "olympics.frequency", "every four years")

    def test_lessons(self):
        self.says("It's my first time snowboarding next week. Should I book a lesson?", "snowboarding.lessons",
                  "edges")
        self.says("Is it worth paying for tennis lessons as an adult?", "tennis.lessons", "grip")
        self.says("Can I learn to surf on my own or do I need an instructor?", "surfing.lessons", "soft-top")
        self.says("Do I need lessons to start playing pickleball?", "generic.lessons", "Group lessons")

    def test_women_greatest(self):
        self.says("Who is the greatest female soccer player of all time?", "soccer.goat_women", "Marta")
        self.says("I just got into the LPGA. Who is the best golfer ever?", "golf.goat_women", "Sorenstam")
        self.says("Who are the best women's basketball players?", "basketball.goat_women", "Taurasi")
        self.says("I'm a woman who just started golf. Who is the best golfer ever?", "golf.goat", "Nicklaus")

    def test_lists(self):
        self.says("Can you name some famous sportswomen?", "sports.female_athletes", "Serena Williams",
                  module="knowledge")
        self.says("My cousin uses a wheelchair. What sports could she try?", "sports.adaptive", "boccia",
                  module="knowledge")

    def test_single_asks(self):
        self.says("What's the maximum number of clubs in a golf bag?", "golf.skill", "14 clubs")
        self.says("Do kids really need shin guards for soccer practice?", "soccer.skill", "compulsory")
        self.says("Why is fighting allowed in the NHL?", "hockey.skill", "five-minute major")
        self.says("How far do the horses run in the Kentucky Derby?", "horse_racing.dimensions", "1 1/4 miles")
        self.says("What's a perfect game in bowling?", "bowling.scoring", "300")
        self.says("I'm new to fantasy football. Any tips on drafting?", "fantasy_sports.draft")

    def test_events_and_leagues_named_in_a_statement(self):
        self.says("I'm looking for information about the Boston Marathon.", "marathon.event:boston marathon",
                  "oldest annual")
        c = self.ask("I'm hoping to learn more about the Champions League.")
        self.assertIn("UEFA", c.text)   # the glossary's "about" ask or the sports module, same entry
        c = self.says("I'm a huge fan of the NHL.", "hockey.fan", "Stanley Cup")
        self.assertTrue(c.text.endswith("?"), c.text)
        c = self.ask("What is the MLS?")
        self.assertEqual((c.module, c.note), ("glossary", "glossary.def:mls"))
        self.says("I'm interested in learning more about volleyball.", "volleyball.overview")

    def test_more_single_asks(self):
        self.says("My nephew wants to learn how to play chess. Where should he start?", "chess.beginner", "castle early")
        self.says("When does the Super Bowl kick off?", "american_football.skill", "6:30 p.m.")
        self.says("Do you know any good jogging routes I could try?", "running.skill", "Strava")
        self.says("I'm shopping for a pair of hockey skates. What should I look for?", "hockey.equipment")

    def test_kinds_within_a_sport(self):
        self.says("My niece just started gymnastics. What are the main events?", "gymnastics.types", "balance beam")
        self.says("What are the different events in track and field?", "track.types", "pole vault")
        self.says("I'm learning about cricket. Which formats are there?", "cricket.types", "Twenty20")
        self.says("What are the basic shots in tennis?", "tennis.skill", "drop shot")
        self.says("I want to try climbing. What kinds are there?", "climbing.types")
        self.says("What are the different events in golf?", "golf.events", "Masters")
        self.says("What are some good plays for my youth basketball team?", "basketball.skill", "pick and roll")
        c = self.ask("I've been climbing stairs for exercise. Is that good for me?")
        self.assertFalse(c.note.startswith("climbing."), c.note)


if __name__ == "__main__":
    unittest.main()
