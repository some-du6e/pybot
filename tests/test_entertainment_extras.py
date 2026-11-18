"""Entertainment asks that used to fall back or get the wrong facet (task #669): outing extras (winter
parks, season passes, rider switch, breakdowns, bag rules, cash, phone charging, teens at festivals,
intermission, concert streams on a TV), screen extras (streaming windows, theater runs, ratings,
release schedules, festival prizes, true crime, where to stream, several services), behind the
scenes (riders, tour logistics, burnout, esports, game making, Greek masks, boy actors, conventions,
teen accounts, location tags) and the second batch (film_tv_more, outing_more, social_stage_more).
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
            ("Should I watch the theatrical cut or the director's cut of Blade Runner?",
             "ent.film_tv_more.directors_cut"),
            ("How come TV shows have shorter seasons than they used to?", "ent.film_tv_more.short_seasons"),
            ("Why does it take years between seasons of Stranger Things?", "ent.film_tv_more.season_gaps"),
            ("Are people getting tired of superhero movies?", "ent.film_tv_more.superhero_fatigue"),
            ("My friend called Zodiac a slow burn thriller. What does that mean?", "ent.film_tv_more.slow_burn"),
            ("Will I be lost if I haven't seen the previous Marvel films?", "ent.film_tv_more.marvel_homework"),
            ("Which Spiderman film is the greatest?", "ent.film_tv_more.best_spider_man"),
            ("Do film festivals screen movies before they come out?", "ent.film_tv_more.festival_premieres"),
            ("If a storm closes the rides at Six Flags, do we get our money back?", "ent.outing_more.rain_refund"),
            ("Should we buy the PhotoPass for our Disney World trip?", "ent.outing_more.ride_photos"),
            ("I'm a veteran. Can I get cheaper tickets at SeaWorld?", "ent.outing_more.military_discount"),
            ("The band postponed the show. Do I get a refund on my tickets?", "ent.outing_more.concert_cancelled"),
            ("I can't make it to the concert next week. Can I get my money back on the tickets?",
             "ent.outing_more.cant_attend"),
            ("How do I avoid festival flu at Glastonbury?", "ent.outing_more.festival_flu"),
            ("Are you supposed to tip the usher in Paris theaters?", "ent.outing_more.tip_ushers"),
            ("Is it ok to open a cough drop during the opera?", "ent.outing_more.theater_noise"),
            ("Will there be gluten free options at the food truck festival?",
             "ent.outing_more.food_festival_vegetarian"),
            ("I missed the band's livestream last night. Can I watch a replay?", "ent.outing_more.stream_replay"),
            ("How can I tell if an Instagram account is fake?", "ent.social_more.fake_accounts"),
            ("Is it safe to accept follow requests from people I don't know?", "ent.social_more.stranger_requests"),
            ("Someone keeps leaving hate comments on my TikTok. How do I make it stop?",
             "ent.social_more.report_harassment"),
            ("My 8 year old refuses to practice violin. Any ideas?", "ent.music_lessons.kid_practice"),
            ("Are online guitar lessons worth it or should I find a real teacher?",
             "ent.music_lessons.online_vs_in_person"),
            ("Where's the best place to find second hand board games?", "ent.board_games.buy_used"),
            ("Why are actors called thespians?", "ent.stage_history.thespis"),
            ("Where did commedia dell arte come from?", "ent.stage_history.commedia"),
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
            "Why is strawberry season so short?",
            "When does season 2 of Wednesday come out?",
            "Which Spider-Man movie should I watch first?",
            "Can I eat during a Broadway show?",
            "Can I watch my daughter's school concert stream later?",
            "My coworker keeps harassing me. What should I do?",
            "Are music streaming apps worth it?",
            "Who was the first actor to play James Bond?",
            "How long is leftover chicken good for?",
            "Can I cancel my flight and get a refund?",
        ]:
            got = note(msg)
            self.assertFalse(any(k in got for k in _NEW), (msg, got))


if __name__ == "__main__":
    unittest.main()
