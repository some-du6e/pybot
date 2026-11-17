"""Sports fact rows (knowledge/sports/facts_*.py), first-step and hardest-part asks, and opinion
asks (knowledge/sports/opinions.py). Invented messages, none copied from the eval sets."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=5).respond(msg)


class SportsFacts(unittest.TestCase):
    CASES = [
        ("My nephew loves the NBA. Who is the tallest player in NBA history?", "basketball.fact", "7 feet 7"),
        ("Who has the most rebounds in NBA history?", "basketball.fact", "Chamberlain"),
        ("I'm reading about basketball history. Who was the first Black player in the NBA?", "basketball.fact",
         "Earl Lloyd"),
        ("I just got into basketball. How do the NBA playoffs work?", "basketball.fact", "Play-In"),
        ("Which NBA player has won the most MVP awards?", "basketball.fact", "Kareem"),
        ("Why do hockey fans in Detroit throw an octopus on the ice?", "hockey.fact", "eight"),
        ("I'm watching my first NHL game. How does overtime work?", "hockey.fact", "three-on-three"),
        ("How many games are in an NHL regular season?", "hockey.fact", "82"),
        ("What are the different kinds of hockey?", "hockey.types", "field hockey"),
        ("What is the longest race at the Olympics?", "olympics.fact", "marathon"),
        ("When were women first allowed to compete in the Olympics?", "olympics.fact", "1900"),
        ("Why are the Olympics held every four years?", "olympics.fact", "Olympiad"),
        ("Which sports are being added for the 2028 Olympics?", "olympics.fact", "flag football"),
    ]

    def test_fact_rows(self):
        for msg, note, needle in self.CASES:
            r = ask(msg)
            self.assertEqual((r.module, r.note), ("sports", note), "%s -> %s" % (msg, r.text[:80]))
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_near_misses(self):
        self.assertNotEqual(ask("What's the youngest age to start playing basketball?").note, "basketball.fact")
        self.assertNotEqual(ask("Who is the youngest player in the NBA right now?").note, "basketball.fact")
        self.assertEqual(ask("What's LeBron James's highest scoring game?").module, "sports")
        self.assertNotEqual(ask("What's LeBron James's highest scoring game?").note, "basketball.fact")


class FirstSteps(unittest.TestCase):
    CASES = [
        ("I want to start curling. What's the most important thing to focus on?", "curling.beginner"),
        ("I'm thinking about trying tennis. What's the hardest part?", "tennis.learn_time"),
        ("I want to get into badminton. What's the first step?", "badminton.beginner"),
        ("I'm going to start boxing classes. What's the most important punch to learn?", "boxing.beginner"),
        ("I want to start training like an Olympic athlete. What's the most important thing to focus on?",
         "olympics.beginner"),
    ]

    def test_first_steps(self):
        for msg, note in self.CASES:
            r = ask(msg)
            self.assertEqual((r.module, r.note), ("sports", note), "%s -> %s" % (msg, r.text[:80]))


class SportsOpinions(unittest.TestCase):
    CASES = [
        ("I've been watching a lot of basketball lately. Who's your favorite player?", "basketball.fav_player",
         "Who's your favorite"),
        ("I'm a huge soccer fan. Do you have a favorite team?", "soccer.fav_team", "support"),
        ("What do you think of cricket?", "cricket.take", "Test"),
        ("I'm a hockey fan. Which team do you root for?", "hockey.fav_team", "Canadiens"),
        ("I love watching the Olympics. What's your favorite Olympic event?", "olympics.fav_event", "Gymnastics"),
        ("What do you like most about rugby?", "rugby.take", "teamwork"),
        ("I'm getting into volleyball. Who's your favorite player?", "volleyball.fav_player", "Hard to pick"),
    ]

    def test_opinions(self):
        for msg, note, needle in self.CASES:
            r = ask(msg)
            self.assertEqual((r.module, r.note), ("sports", note), "%s -> %s" % (msg, r.text[:80]))
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_not_about_the_sport(self):
        for msg in ("What do you think about the new three point rule in basketball?",
                    "What do you think I should eat before a basketball game?",
                    "What do you think about LeBron James?"):
            self.assertNotIn(".take", ask(msg).note or "", msg)


class NationsAndTeams(unittest.TestCase):
    def test_nations(self):
        for msg, note in (("Which country is best at table tennis?", "table_tennis.nations"),
                          ("I'm taking up judo. Which country is the best at Olympic judo?", "martial_arts.nations"),
                          ("Which nation dominates archery?", "archery.nations"),
                          ("I'm a big hockey fan. Which country is the best at hockey?", "hockey.nations"),
                          ("I'm a basketball fan. Which NBA team is the best?", "basketball.teams")):
            r = ask(msg)
            self.assertEqual((r.module, r.note), ("sports", note), "%s -> %s" % (msg, r.text[:80]))

    def test_host_still_host(self):
        for msg in ("Which country will host the next World Cup?", "Which city hosted the 2012 Olympics?"):
            self.assertTrue(ask(msg).note.endswith(".host"), msg)


class MoreFacts(unittest.TestCase):
    def test_swimming_and_games(self):
        for msg, note, needle in (
                ("I want to start swimming laps. What is the fastest swimming stroke?", "swimming.fact", "freestyle"),
                ("Which swimming stroke is the hardest to learn?", "swimming.fact", "butterfly"),
                ("I'm getting into archery. What is the Olympic archery distance?", "archery.fact", "70 meters"),
                ("How high is the highest Olympic diving board?", "olympics.fact", "10 m")):
            r = ask(msg)
            self.assertEqual((r.module, r.note), ("sports", note), "%s -> %s" % (msg, r.text[:80]))
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_basketball_rules_say_the_object(self):
        self.assertIn("hoop", ask("My niece wants to learn basketball. How do you play it?").text)


if __name__ == "__main__":
    unittest.main()
