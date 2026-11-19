"""Round-5 Entertainment asks (task #848, knowledge/entertainment/asks_round5.py). Invented messages,
never dev prompts: each ask reaches its entry, and near misses keep their own answers."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.note or c.module


class Round5AsksReachTheirEntryTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("We cleaned out my grandparents' attic and found vintage Monopoly sets. Are they worth any money?",
             "ent.r5.board_game_value"),
            ("How many games does a decent board game collection need?",
             "ent.r5.board_game_collection_size"),
            ("Is there an easy way to catalog all the board games I own?", "ent.r5.board_game_tracking"),
            ("Which app is best for making cards when you design your own card game?",
             "ent.r5.board_game_design_software"),
            ("My cousin and I invented a board game. Is Kickstarter a good way to fund it?",
             "ent.r5.board_game_crowdfunding"),
            ("Where can I find Catan tournaments in my area?", "ent.r5.board_game_tournament_find"),
            ("Is it rude to talk during a chess tournament game?", "ent.r5.board_game_tournament_etiquette"),
            ("What does a road crew actually do all day on a band's tour?", "ent.r5.roadie_jobs"),
            ("Which section gives the best view at an arena concert?", "ent.r5.arena_best_seats"),
            ("My kids missed the Fortnite concert last night. Can they still watch it?", "ent.r5.in_game_concerts"),
            ("At Lollapalooza last year we got separated and couldn't find each other. How do we avoid that?",
             "ent.r5.festival_lost_friends"),
            ("Why do so many directors still use practical effects instead of CGI?", "ent.r5.practical_vs_cgi"),
            ("A new comedy got a B on CinemaScore. Is that bad?", "ent.r5.cinemascore"),
            ("When I pick a film, should I go by critic reviews or audience ratings on Rotten Tomatoes?",
             "ent.r5.critics_vs_audience"),
            ("My wife doesn't like science fiction. Which movie could get her into it?",
             "ent.r5.scifi_for_non_fans"),
            ("My son finds music theory boring. How can I make it fun for him?", "ent.r5.kids_music_theory"),
            ("What makes K-pop such a big deal around the world?", "ent.r5.kpop_popular"),
            ("My coworker told me her engagement news. Can I post about it before she announces it?",
             "ent.r5.post_friends_news"),
            ("How do I switch my Instagram to a private account?", "ent.r5.instagram_private"),
            ("Is it worth paying for Hootsuite, or are the free Instagram insights good enough for my shop?",
             "ent.r5.free_analytics_tools"),
            ("I always tell myself just one more episode and end up watching five. How do I stop binging?",
             "ent.r5.stop_one_more_episode"),
            ("What shows could I binge in a single weekend?", "ent.r5.weekend_binge"),
            ("My brother loves The Mandalorian. Would a Funko Pop make a good birthday present?",
             "ent.r5.funko_gift"),
            ("Which website has the most trustworthy reviews for new TV series?", "ent.r5.tv_review_sources"),
            ("Should I watch the original British version of The Office or the American one?",
             "ent.r5.office_us_vs_uk"),
            ("What are the best movies based on video games?", "ent.r5.shows_based_on_games"),
            ("I've never played the games. Will I still enjoy the Arcane series?",
             "ent.r5.adaptation_without_playing"),
            ("I'm stage managing our school musical. How can the director give the cast notes kindly?",
             "ent.r5.actor_notes"),
            ("Do people always do a standing ovation at the end of a Broadway musical?",
             "ent.r5.standing_ovation"),
            ("Who wrote the first Broadway musical, and when did musicals begin?",
             "ent.r5.broadway_musicals_history"),
            ("Is Wicked okay for my 7 year old, or is the musical too scary?", "ent.r5.show_age_guide"),
            ("Everyone says Disco Elysium has the best writing ever. Is it worth playing?",
             "ent.r5.game_story_worth"),
            ("I'm not much of a gamer. Which story-driven games should I start with?",
             "ent.r5.story_games_for_beginners"),
            ("How do teams qualify for an esports tournament like Worlds?", "ent.r5.esports_tournament_format"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class Round5NearMissesTest(unittest.TestCase):
    def test_near_misses_keep_their_answers(self):
        for msg, wrong in [
            ("How do I keep my phone charged at a three-day festival?", "ent.r5.festival_lost_friends"),
            ("My daughter got lost at the county fair. How do I teach her what to do?",
             "ent.r5.festival_lost_friends"),
            ("What are the most popular K-pop groups right now?", "ent.r5.kpop_popular"),
            ("How should I announce my own pregnancy on Instagram?", "ent.r5.post_friends_news"),
            ("Should my 13-year-old have a private Instagram account?", "ent.r5.instagram_private"),
            ("Where are the best seats for a Lakers game at the arena?", "ent.r5.arena_best_seats"),
            ("What are the best seats in a Broadway theater?", "ent.r5.arena_best_seats"),
            ("Is The Last of Us show on HBO worth watching?", "ent.r5.game_story_worth"),
            ("I can't sleep after binge-watching late. What should I do?", "ent.r5.stop_one_more_episode"),
            ("How long would it take to binge all of Friends?", "ent.r5.weekend_binge"),
            ("How do I give my employees feedback without hurting them?", "ent.r5.actor_notes"),
            ("What age should my kid be to watch The Lion King movie?", "ent.r5.show_age_guide"),
            ("What's the value of playing board games with toddlers?", "ent.r5.board_game_value"),
            ("Where can I find a pickleball tournament near me?", "ent.r5.board_game_tournament_find"),
            ("Where can I watch esports tournaments live?", "ent.r5.esports_tournament_format"),
            ("We backed a board game on Kickstarter and it never arrived. What can we do?",
             "ent.r5.board_game_crowdfunding"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), wrong)


if __name__ == "__main__":
    unittest.main()
