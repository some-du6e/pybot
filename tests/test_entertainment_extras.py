"""Entertainment asks that used to fall back or get the wrong facet (task #669): outing extras (winter
parks, season passes, rider switch, breakdowns, bag rules, cash, phone charging, teens at festivals,
intermission, concert streams on a TV), screen extras (streaming windows, theater runs, ratings,
release schedules, festival prizes, true crime, where to stream, several services) and behind the
scenes (riders, tour logistics, burnout, esports, game making, Greek masks, boy actors, conventions,
teen accounts, location tags). Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class ExtrasReachTheirEntryTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("Which amusement parks stay open all year round?", "ent.outing_extras.winter_parks"),
            ("Will Cedar Point be closed in February?", "ent.outing_extras.winter_parks"),
            ("Thinking about annual passes for Disneyland since we're 30 minutes away. Good idea?",
             "ent.outing_extras.season_pass"),
            ("Can my husband and I take turns on Space Mountain with child swap?", "ent.outing_extras.rider_switch"),
            ("What do they do if a coaster breaks down halfway through?", "ent.outing_extras.ride_breakdown"),
            ("Is there a size limit for purses at the arena?", "ent.outing_extras.concert_bag_policy"),
            ("Are hydration packs allowed at Coachella?", "ent.outing_extras.festival_bag_policy"),
            ("Is the county fair cash only?", "ent.outing_extras.cash_or_card"),
            ("Will one power bank be enough for a three-day festival?", "ent.outing_extras.phone_charging"),
            ("Is it okay to let my 16 year old go to a festival without an adult?", "ent.outing_extras.festival_teens"),
            ("Is it ok to go to the bathroom during intermission?", "ent.outing_extras.intermission_seat"),
            ("Can I cast a virtual concert to my smart TV?", "ent.outing_extras.livestream_on_tv"),
            ("How soon after theaters do movies come out on Netflix?", "ent.screen_extras.streaming_window"),
            ("How long do films usually play in theaters for?", "ent.screen_extras.theater_run"),
            ("How does Nielsen know how many people watch a show?", "ent.screen_extras.tv_ratings"),
            ("Why do some shows come out weekly instead of all at once?", "ent.screen_extras.release_schedule"),
            ("Who picks the winner of the Palme d'Or?", "ent.screen_extras.palme_dor"),
            ("Which films are up for the Golden Bear at the Berlinale?", "ent.screen_extras.golden_bear"),
            ("What's so special about winning the Golden Lion at Venice?", "ent.screen_extras.golden_lion"),
            ("What should someone who likes true crime watch?", "ent.screen_extras.true_crime_picks"),
            ("How can I find out which service has a certain movie?", "ent.screen_extras.where_to_stream"),
            ("We pay for four streaming services. Should we cancel some?", "ent.screen_extras.several_services"),
            ("What kind of stuff do rock stars put in their riders?", "ent.behind_scenes.rider"),
            ("How do huge stadium tours move the stage between cities?", "ent.behind_scenes.tour_logistics"),
            ("How do bands avoid burnout on long tours?", "ent.behind_scenes.tour_burnout"),
            ("What does a typical day look like for a Valorant pro team?", "ent.behind_scenes.esports_practice"),
            ("Will video games ever be an Olympic sport?", "ent.behind_scenes.esports_olympics"),
            ("How many years does it take to develop a big video game?", "ent.behind_scenes.game_dev_time"),
            ("How do I become a narrative designer?", "ent.behind_scenes.narrative_designer"),
            ("What were the masks in Greek tragedy for?", "ent.behind_scenes.greek_masks"),
            ("Who played the female roles in Shakespeare's plays?", "ent.behind_scenes.women_on_stage"),
            ("Is Gen Con worth going to if I love board games?", "ent.behind_scenes.board_game_convention"),
            ("My son is 12 and wants TikTok. Should his account be public?", "ent.behind_scenes.teen_private_account"),
            ("Is it a bad idea to geotag my vacation photos?", "ent.behind_scenes.location_tagging"),
        ]:
            self.assertTrue(note(msg).endswith(want), (msg, note(msg)))

    def test_near_misses_stay_out(self):
        for msg in [
            "Is the America the Beautiful annual pass worth it?",
            "My car broke down on the way to the beach. What should I do?",
            "What should I bring in my bag for a day at the beach?",
            "Do they charge for parking at the stadium?",
            "Can I bring my toddler to a music festival?",
            "How long is the drive to Universal Orlando?",
            "What does the PG-13 rating mean?",
            "Do I need riders on my life insurance policy?",
            "How long does it take to beat Elden Ring?",
            "Should I wear a face mask on a crowded plane?",
            "Who was Shakespeare's wife?",
            "What are the pros and cons of board games for kids?",
            "Should I make my own Instagram private?",
            "Should I share my location with my boyfriend?",
            "How do I train for a half marathon?",
            "How do I train to go pro in Valorant?",
            "Which golfer was called the Golden Bear?",
        ]:
            got = note(msg)
            self.assertFalse(".outing_extras." in got or ".screen_extras." in got or ".behind_scenes." in got,
                             (msg, got))


if __name__ == "__main__":
    unittest.main()
