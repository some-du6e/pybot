"""Entertainment asks that used to fall back or get the wrong facet (task #669): outing extras (winter
parks, season passes, rider switch, breakdowns, bag rules, cash, phone charging, teens at festivals,
intermission, concert streams on a TV), screen extras (streaming windows, theater runs, ratings,
release schedules, festival prizes, true crime, where to stream, several services), behind the
scenes (riders, tour logistics, burnout, esports, game making, boy actors, conventions, location tags) and the second batch (film_tv_more, outing_more, social_stage_more).
Invented messages, never dev prompts."""

import unittest

from pybot import Bot


_NEW = (".outing_extras.", ".screen_extras.", ".behind_scenes.", ".film_tv_more.", ".outing_more.", ".social_more.",
        ".music_lessons.", ".board_games.buy_used", ".stage_history.")


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class ExtrasReachTheirEntryTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("Are hydration packs allowed at Coachella?", "ent.outing_extras.festival_bag_policy"),
            ("Is it okay to let my 16 year old go to a festival without an adult?", "ent.outing_extras.festival_teens"),
            ("How soon after theaters do movies come out on Netflix?", "ent.screen_extras.streaming_window"),
            ("How long do films usually play in theaters for?", "ent.screen_extras.theater_run"),
            ("What kind of stuff do rock stars put in their riders?", "ent.behind_scenes.rider"),
            ("What does a typical day look like for a Valorant pro team?", "ent.behind_scenes.esports_practice"),
            ("How many years does it take to develop a big video game?", "ent.behind_scenes.game_dev_time"),
            ("Who played the female roles in Shakespeare's plays?", "ent.behind_scenes.women_on_stage"),
            ("Is it a bad idea to geotag my vacation photos?", "ent.behind_scenes.location_tagging"),
            ("How come TV shows have shorter seasons than they used to?", "ent.film_tv_more.short_seasons"),
            ("Will I be lost if I haven't seen the previous Marvel films?", "ent.film_tv_more.marvel_homework"),
            ("Do film festivals screen movies before they come out?", "ent.film_tv_more.festival_premieres"),
            ("If a storm closes the rides at Six Flags, do we get our money back?", "ent.outing_more.rain_refund"),
            ("I'm a veteran. Can I get cheaper tickets at SeaWorld?", "ent.outing_more.military_discount"),
            ("The band postponed the show. Do I get a refund on my tickets?", "ent.outing_more.concert_cancelled"),
            ("I can't make it to the concert next week. Can I get my money back on the tickets?",
             "ent.outing_more.cant_attend"),
            ("Will there be gluten free options at the food truck festival?",
             "ent.outing_more.food_festival_vegetarian"),
            ("I missed the band's livestream last night. Can I watch a replay?", "ent.outing_more.stream_replay"),
            ("Someone keeps leaving hate comments on my TikTok. How do I make it stop?",
             "ent.social_more.report_harassment"),
            ("My 8 year old refuses to practice violin. Any ideas?", "ent.music_lessons.kid_practice"),
        ]:
            self.assertTrue(note(msg).endswith(want), (msg, note(msg)))

    def test_near_misses_stay_out(self):
        for msg in [
            "Is the America the Beautiful annual pass worth it?",
            "My car broke down on the way to the beach. What should I do?",
            "Can I bring my toddler to a music festival?",
            "Do I need riders on my life insurance policy?",
            "How do I train to go pro in Valorant?",
            "When does season 2 of Wednesday come out?",
            "Which Spider-Man movie should I watch first?",
            "Who was the first actor to play James Bond?",
            "How long is leftover chicken good for?",
            "How do the riders in the Tour de France win stages?",
        ]:
            got = note(msg)
            self.assertFalse(any(k in got for k in _NEW), (msg, got))


if __name__ == "__main__":
    unittest.main()
