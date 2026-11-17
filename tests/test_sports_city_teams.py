"""Local pro teams for a named place (pybot/modules/sports_city_teams.py)."""

import unittest

from pybot import Bot
from pybot.modules.sports_city_teams import reply
from pybot.understanding.normalize import normalize


def ask(msg, focus=None):
    t = normalize(msg)
    return reply(normalize(focus) if focus else t, t)


class CityTeamsTest(unittest.TestCase):
    def test_city_lists_its_teams(self):
        for msg, rid, team in [
            ("Just moved near Chicago. What sports teams are there?", "chicago", "the Blackhawks"),
            ("What pro teams play in the Twin Cities?", "twin_cities", "the Vikings"),
            ("I just moved to Philly, who should I cheer for?", "philadelphia", "the Eagles"),
            ("Which teams are based in Texas?", "texas", "Houston Astros"),
            ("What soccer clubs are there in Manchester?", "manchester", "Manchester City"),
            ("Any good teams to follow in Atlanta?", "atlanta", "the Braves"),
        ]:
            found = ask(msg)
            self.assertIsNotNone(found, msg)
            self.assertEqual(found[0], rid, msg)
            self.assertIn(team, found[1], msg)

    def test_place_in_ask_or_last_named(self):
        found = ask("We're relocating from Miami to Seattle. Which teams should we root for?",
                    "Which teams should we root for?")
        self.assertEqual(found[0], "seattle")

    def test_league_asks(self):
        found = ask("What hockey team plays in Pittsburgh?")
        self.assertEqual(found[0], "pittsburgh.nhl")
        self.assertTrue(found[1].startswith("Pittsburgh's hockey team is the Penguins."))
        found = ask("Does Seattle have an NBA team?")
        self.assertEqual(found[0], "seattle.no_nba")
        self.assertTrue(found[1].startswith("No, "))
        self.assertIn("the Storm play in the WNBA", found[1])
        self.assertIn("an MLB team", ask("Is there an MLB team in Las Vegas?")[1])

    def test_near_misses(self):
        for msg in ["Are the Red Sox a good team this year?",
                    "Our team is flying to Denver for a tournament. What should we do there?",
                    "I want to join a rec soccer team in Denver. Any tips?",
                    "Which team won the Super Bowl in Miami?",
                    "What are some fun team building ideas in Austin?",
                    "What's the best pizza in New York?",
                    "Are there any college teams in Boston worth watching?"]:
            self.assertIsNone(ask(msg), msg)

    def test_bot_routes_it(self):
        c = Bot(seed=1).respond("Big sports fan here. What local teams are in the Denver area?")
        self.assertEqual(c.module, "sports_city_teams")
        self.assertIn("the Broncos", c.text)


if __name__ == "__main__":
    unittest.main()
