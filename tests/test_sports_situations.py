"""Bare asks after a sports situation, "popular X" list asks, and the thin-sport cells
(pybot/modules/sports.py, knowledge/sports/thin_sports.py, glossary/sports_terms_more.py)."""

import unittest

from pybot import Bot


class SportsSituationTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def says(self, msg, note, *needles, module="sports"):
        c = self.ask(msg)
        self.assertEqual((c.module, c.note), (module, note), "%s -> %s %s" % (msg, c.note, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_sports(self, msg, prefix=""):
        c = self.ask(msg)
        self.assertFalse(c.module == "sports" and (c.note or "").startswith(prefix),
                         "%s -> %s %s" % (msg, c.note, c.text[:80]))

    def test_starting_out_gets_the_beginner_cell(self):
        self.says("I've just begun learning to surf. Do you have any tips?", "surfing.beginner", "soft-top")
        self.says("I'm trying to learn how to ice skate this winter. Any advice?", "figure_skating.beginner")
        self.says("We're going to try rock climbing at the indoor gym on Saturday. Any tips?", "climbing.beginner")
        self.says("I'm signing my son up for gymnastics. Do you have any advice?", "gymnastics.beginner")
        self.says("I'm getting into cycling this spring. Do you have any recommendations?", "cycling.beginner")
        self.says("My friends and I are starting a fantasy football league. Any tips?", "fantasy_sports.beginner")
        self.says("I'm getting into chess. Can you help me?", "chess.beginner")

    def test_working_on_their_game_gets_the_improve_cell(self):
        self.says("I'm trying to improve my bowling average. Do you have any tips?", "bowling.improve")
        self.says("I've been working on my golf game all summer. Any suggestions?", "golf.improve")
        self.says("I'm struggling to keep up with the other kids on my soccer team. Any advice?", "soccer.improve")

    def test_coaching_and_competing(self):
        self.says("I'm the new coach of my daughter's softball team. Do you have any tips?", "generic.coaching")
        self.says("I'm starting to coach a youth baseball team. Any advice?", "generic.coaching")
        self.says("I'm playing in a charity golf scramble next month. Any tips?", "generic.compete", "warm up")
        self.says("I'm competing in my first powerlifting meet. Any advice?", "generic.compete")
        self.says("I'm swimming in a race at the lake this weekend. Any tips?", "generic.compete")

    def test_inferred_answers_score_under_stated_ones(self):
        self.assertLess(self.ask("I'm learning to surf. Any tips?").score, 0.8)
        self.assertEqual(self.ask("I'm learning to surf. Any tips for a beginner?").score, 0.8)

    def test_buying_gear(self):
        self.says("I'm looking for a good basketball for playing outside. Any suggestions?", "basketball.equipment")
        self.says("I'm buying a new volleyball for the beach. Any tips?", "volleyball.equipment")

    def test_near_misses_stay_out(self):
        for msg in ["I'm learning to cook. Do you have any tips?",
                    "I'm learning to play the guitar. Any tips?",
                    "I'm starting a new job next week. Do you have any tips?",
                    "I'm entering a baking competition. Any tips?",
                    "I'm looking for a good yoga mat. Any suggestions?",
                    "I'm looking for a new pair of shoes for work. Any suggestions?"]:
            self.not_sports(msg)
        # A ball named like its sport is only gear at the end of its phrase.
        self.not_sports("I'm looking for some basketball tips.", "basketball.equipment")
        self.not_sports("I'm looking for a football camp for my son. Any suggestions?", "american_football.equipment")
        # "What is it?" after the same context wants the overview, not tips.
        self.not_sports("I'm learning to surf. What is it?", "surfing.beginner")

    def test_popular_lists_name_their_aspect(self):
        self.says("I'm getting into tennis. What are some popular tournaments?", "tennis.events", "Wimbledon")
        self.says("I'm new to golf. What are some popular tournaments to watch?", "golf.events", "Masters")
        self.says("I'm getting into soccer. What are some popular teams to follow?", "soccer.teams")
        self.says("I'm interested in tennis. Who are some popular players?", "tennis.famous")
        self.says("I'm interested in cricket. What are some popular leagues?", "cricket.events")
        # Lists the sport's cells don't hold still go to the examples module.
        self.not_sports("I'm interested in water sports. What are some popular ones?")

    def test_figure_skating_cells(self):
        self.says("I'm into figure skating. What are the different disciplines?", "figure_skating.types", "ice dance")
        self.says("I love watching ice skating. How did figure skating start?", "figure_skating.origin", "1896")
        self.says("Is figure skating an Olympic sport?", "figure_skating.olympic", "1908")
        self.says("I'm interested in figure skating. What are the rules?", "figure_skating.rules", "free skate")
        self.says("I'm a figure skating fan. What are the biggest competitions?", "figure_skating.events",
                  "World Championships")
        self.says("I love ice skating. How long does a figure skating program last?", "figure_skating.format")
        self.says("I'm watching figure skating on TV. What are the different jumps?", "figure_skating.skill", "axel")
        self.says("I'm learning to figure skate. How do I land my first jump?", "figure_skating.skill", "waltz jump")
        self.says("How do figure skaters spin without getting dizzy?", "figure_skating.skill", "inner ear")
        self.says("Why do figure skaters spin faster when they pull their arms in?", "figure_skating.skill",
                  "smaller circle")

    def test_glossary_terms(self):
        self.says("I'm watching the Winter Olympics. What is a triple axel?", "glossary.def:axel",
                  "three and a half", module="glossary")
        self.says("I'm new to golf. What is a handicap?", "glossary.def:handicap", "scratch", module="glossary")
        self.says("What is the green jacket in golf?", "glossary.def:green jacket", "Masters", module="glossary")
        self.says("What is the Iditarod?", "glossary.def:iditarod", "Nome", module="glossary")
        c = self.ask("I have a handicap parking permit. Where can I park?")
        self.assertNotIn("strokes", c.text)

    def test_records_and_routines(self):
        self.says("I'm a soccer fan. Who has won the most Ballon d'Or awards?", "soccer.records", "Messi")
        self.says("I'm watching gymnastics. How long is a floor routine?", "gymnastics.format", "90 seconds")
        self.not_sports("Which movie has won the most awards ever?")
        self.not_sports("My kids need a bedtime routine. How long should it be?")


if __name__ == "__main__":
    unittest.main()


class SportsCompareTest(unittest.TestCase):
    def pair(self, msg, pid):
        c = Bot(seed=3).respond(msg)
        self.assertEqual((c.module, c.note), ("compare", pid), "%s -> %s %s" % (msg, c.note, c.text[:80]))

    def test_skating_and_boards(self):
        self.pair("Is figure skating basically the same thing as ice skating?", "skating.figure_ice")
        self.pair("How is ice dancing different from figure skating?", "skating.disciplines")
        self.pair("Which is harder, figure skating or gymnastics?", "skating.figure_gymnastics")
        self.pair("My son can't decide between figure skates and hockey skates. Which is better?",
                  "skating.figure_hockey_skates")
        self.pair("Is roller skating easier than ice skating?", "skating.ice_roller")
        self.pair("Should I buy quad skates or inline skates?", "skating.quad_inline")
        self.pair("Longboard or skateboard for a beginner?", "boards.skateboard_longboard")

    def test_combat_and_endurance(self):
        self.pair("Should I take judo or BJJ for self-defense?", "martial.judo_bjj")
        self.pair("Is the UFC the same thing as MMA?", "martial.mma_ufc")
        self.pair("How is an ironman different from a regular triathlon?", "endurance.triathlon_ironman")
        self.pair("How is snooker different from pool?", "cue.pool_snooker_billiards")

    def test_games_leagues_and_gear(self):
        self.pair("Is cricket similar to baseball?", "sport.baseball_cricket")
        self.pair("Is squash harder than racquetball?", "sport.squash_racquetball")
        self.pair("Is the Special Olympics the same as the Paralympics?", "olympics.paralympics_special")
        self.pair("Should I get an indoor or outdoor basketball?", "gear.indoor_outdoor_basketball")
        self.pair("Is a wood or metal bat better for high school?", "gear.wood_metal_bats")

    def test_existing_pairs_still_win(self):
        self.pair("What's the difference between soccer and football?", "sport.soccer_football")
        self.pair("What's the difference between tennis and badminton?", "sport.racket_sports")
        c = Bot(seed=3).respond("Should I get an indoor or outdoor cat?")
        self.assertNotEqual(c.note, "gear.indoor_outdoor_basketball")


class SportsFansTest(unittest.TestCase):
    def entry(self, msg, eid):
        c = Bot(seed=3).respond(msg)
        self.assertEqual((c.module, c.note), ("knowledge", eid), "%s -> %s %s" % (msg, c.note, c.text[:80]))

    def not_entry(self, msg, prefix="sports.fans."):
        c = Bot(seed=3).respond(msg)
        self.assertFalse((c.note or "").startswith(prefix), "%s -> %s %s" % (msg, c.note, c.text[:80]))

    def test_fan_life(self):
        self.entry("We just moved to a new city. How do we pick a team to root for?", "sports.fans.pick_team")
        self.entry("I'm a big fan of our town's high school teams. How can I show my support?", "sports.fans.support_local")
        self.entry("I want to go to more games in person this year. Any tips?", "sports.fans.attend_games")
        self.entry("What's the easiest way to keep up with my teams' scores?", "sports.fans.keep_up")
        self.entry("My husband loves sports but I'm not a sports fan. How can I get into it?",
                   "sports.fans.partner_interest")
        self.entry("Which sports have the most passionate fans in the world?", "sports.fans.passionate")
        self.entry("Who do you think is the greatest athlete of all time?", "sports.fans.greatest_athlete")
        self.entry("I love sports. How do I start a career in sports marketing?", "sports.fans.career")
        self.entry("I'm hosting a Super Bowl party. Any ideas?", "sports.fans.watch_party")
        self.entry("My son wants a sports themed birthday party. Any ideas?", "sports.fans.themed_party")
        self.entry("Tell me some fun sports trivia.", "sports.fans.trivia")
        self.entry("I love sports. How can I get involved in youth sports as a volunteer?", "sports.fans.community")
        self.entry("Do you like sports? What's your favorite sport to watch?", "sports.fans.bot_favorite")

    def test_near_misses(self):
        self.not_entry("How can I support my local small businesses?")
        self.not_entry("I'm a manager. How do I pick a team for my next project?")
        self.not_entry("How can I keep up with my homework?")
        self.not_entry("I'm planning a movie watch party for my friends. Any ideas?")
        self.not_entry("What are some fun facts about cats?")
        self.not_entry("My partner isn't into hiking. How can I get them interested?")
        self.not_entry("I want to join a local team to play on. Any tips?")


class SportsCompetitionsTest(unittest.TestCase):
    def note(self, msg):
        c = Bot(seed=3).respond(msg)
        return c.module, c.note

    def test_competitions_for_thin_sports(self):
        self.assertEqual(self.note("My daughter loves gymnastics. What are the biggest competitions to watch?"),
                         ("sports", "gymnastics.events"))
        self.assertEqual(self.note("Are there any table tennis tournaments I can watch?"),
                         ("sports", "table_tennis.events"))
        self.assertEqual(self.note("What are some popular surfing contests?"), ("sports", "surfing.events"))
        self.assertEqual(self.note("I just got into darts. What are the major competitions?"), ("sports", "darts.events"))

    def test_disciplines_keep_the_kinds_cell(self):
        self.assertEqual(self.note("I'm watching gymnastics. What are the main events?"), ("sports", "gymnastics.types"))
        self.assertEqual(self.note("What are the different events in swimming?"), ("sports", "swimming.types"))
        self.assertEqual(self.note("What are the different events in golf?"), ("sports", "golf.events"))
        self.assertEqual(self.note("Who has won the most world championships in gymnastics?"),
                         ("sports", "gymnastics.records"))


class SportsTeamKindsTest(unittest.TestCase):
    def reply(self, msg):
        c = Bot(seed=3).respond(msg)
        return c.module, c.note

    def test_team_and_individual_sports(self):
        self.assertEqual(self.reply("In PE we're learning about sports. What is a team sport?"),
                         ("glossary", "glossary.def:team sport"))
        self.assertEqual(self.reply("How are team sports different from individual sports?"),
                         ("compare", "sport.team_individual"))
        self.assertEqual(self.reply("Is a team sport or an individual sport better for staying healthy?")[0], "compare")
        self.assertEqual(self.reply("Can playing team sports help me make new friends?"),
                         ("knowledge", "sports.team.friends"))
        self.assertEqual(self.reply("Which is the oldest team sport in history?"), ("knowledge", "sports.team.oldest"))

    def test_better_is_not_betting(self):
        self.assertNotEqual(self.reply("Are team sports better than solo sports for adults?")[1], "sports.betting")
        self.assertEqual(self.reply("Is sports betting legal where I live?")[1], "sports.betting")


class SportsNearMissTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=3).respond(msg)

    def test_family_games_are_not_practice(self):
        for msg in ["What are some fun Easter games for the kids?",
                    "I'm planning a birthday party. What are some fun games for the kids?",
                    "We're having a picnic. Any good outdoor games for the kids?"]:
            self.assertNotIn("coaching", self.reply(msg).note or "", msg)
        self.assertEqual(self.reply("I coach a U10 soccer team. What are some fun games for the kids?").note,
                         "soccer.coaching")

    def test_brief_near_misses(self):
        c = self.reply("What's the best fantasy sports app?")
        self.assertFalse(c.module == "sports_injuries" or (c.note or "") in ("sports.score_apps", "generic.nutrition"), c.note)
        c = self.reply("I'm watching the game at a bar tonight. What should I order?")
        self.assertFalse((c.note or "").endswith((".beginner", ".improve", ".compete", ".coaching")), c.note)
