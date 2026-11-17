"""Sports in general, with no one sport named (pybot/knowledge/sports/general.py)."""

import unittest

from pybot import Bot


class SportsGeneralTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=13).respond(msg)

    def says(self, msg, note, *needles):
        c = self.ask(msg)
        self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)

    def not_note(self, msg, prefix):
        c = self.ask(msg)
        self.assertFalse(c.note.startswith(prefix), "%s -> %s" % (msg, c.note))

    def test_watching_and_following(self):
        self.says("We just cancelled cable. How can we still watch the NFL games?", "sports.watch_without_cable",
                  "YouTube TV")
        self.says("Which app is best for live scores?", "sports.score_apps", "theScore")
        self.says("Can you recommend a few classic sports films for movie night?", "sports.movies", "Rocky")
        self.says("My brother is a huge baseball fan. What gift should I get him?", "sports.fan_gifts", "jersey")
        self.says("We're thinking of buying season tickets for the Bears. Worth it?", "sports.season_tickets",
                  "home games")

    def test_by_country(self):
        self.says("What sports are popular in Brazil?", "sports.country.brazil", "volleyball")
        self.says("I'm traveling to India next month. What sport do people there love?", "sports.country.india",
                  "Cricket")
        self.says("What is New Zealand's national sport?", "sports.country.new_zealand", "All Blacks")

    def test_kids_and_pros(self):
        self.says("How can I get my daughter excited about sports?", "sports.kids_interest", "fun")
        self.says("What are the benefits of team sports for children?", "sports.kids_benefits", "teamwork")
        self.says("Should my son do a team sport or an individual sport?", "sports.team_vs_individual",
                  "self-reliance")
        self.says("What do Olympians eat to fuel their training?", "sports.pro_diet", "calories")
        self.says("My son has asthma. Can he still play soccer?", "sports.asthma", "inhaler")

    def test_odds_and_ends(self):
        self.says("What was the first sport ever played?", "sports.choose.oldest", "Wrestling")
        self.says("Any drills to improve my reaction time as a goalie?", "sports.hand_eye", "reaction-ball")
        self.says("We're planning an office olympics. What games should we include?", "sports.office_sports_day",
                  "tug of war")
        self.says("I want to try a new sport this summer. Any ideas?", "sports.new_to_try", "Pickleball")

    def test_near_misses(self):
        self.not_note("What's a good app for checking my kids' test scores?", "sports.")
        self.not_note("I play the French horn in a band. Any practice tips?", "sports.country")
        self.not_note("What was the first sports car ever made?", "sports.choose.oldest")
        self.not_note("I'm a big fan of Taylor Swift. Any gift ideas for my friend?", "sports.fan_gifts")
        self.not_note("How can I watch my favorite shows without cable?", "sports.watch")
        self.not_note("We're having turkey for Thanksgiving and watching football. What sides should I make?",
                      "sports.country")


if __name__ == "__main__":
    unittest.main()
