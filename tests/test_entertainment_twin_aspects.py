"""Entertainment aspect entries (knowledge/entertainment/*_aspects.py): film festivals, effects, genre
labels, review scores, binge-watching, cinema savings, fan gifts, own-game balance, esports, game
storytelling, theater, theme parks with kids, resale tickets, social posts and lo-fi music.
Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class AspectRoutingTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("We're heading to Sundance for the first time in January. How do we get the most out of it?",
             "ent.film_tv.film_festival_tips"),
            ("Was Jurassic Park all CGI or were there real puppets?", "ent.film_tv.jurassic_park_effects"),
            ("What exactly is film noir?", "ent.film_tv.noir"),
            ("What does the Rotten Tomatoes percentage actually measure?", "ent.film_tv.rotten_tomatoes"),
            ("I stayed up until 3am watching episodes again. How do I stop bingeing at night?",
             "ent.film_tv.binge_watching_sleep"),
            ("Movie tickets are so expensive now. How can I save money at the cinema?",
             "ent.film_tv.cinema_save_money"),
            ("My brother loves The Office. What merch would make a good present?", "ent.film_tv.fan_gift"),
            ("How can I make my homemade card game fair for everyone?", "ent.game_aspects.board_game_balance"),
            ("What does roguelite mean in games?", "ent.game_aspects.roguelike"),
            ("Why does Elden Ring tell its story through item text?",
             "ent.game_aspects.environmental_storytelling"),
            ("How should I keep my board games organized on shelves?", "ent.game_aspects.board_game_storage"),
            ("What happens if you show up late to a play?", "ent.outing_aspects.theater_late"),
            ("My 2 year old, does she need a ticket for the theme park?", "ent.outing_aspects.toddler_ticket"),
            ("Are Halloween Horror Nights too scary for an 8 year old?", "ent.outing_aspects.halloween_park_kids"),
            ("How do I tell if a Ticketmaster resale ticket is real?", "ent.outing_aspects.resale_legit"),
            ("Is it rude to ask a friend to delete a photo of me?", "ent.social_aspects.untag_photo"),
            ("What is the best metric to judge my TikTok posts?", "ent.social_aspects.engagement_metric"),
            ("Is it too late to learn to read music at 50?", "ent.music_aspects.adult_learn_read_music"),
            ("Is there an end credits scene in the new Deadpool?", "ent.film_tv.post_credits"),
            ("What does limited series mean on TV?", "ent.film_tv.limited_series"),
            ("Why do so many good shows get cancelled after one season?", "ent.film_tv.show_cancelled"),
            ("How do I avoid spoilers for a show I'm behind on?", "ent.film_tv.avoid_spoilers"),
            ("Why are movies so long these days?", "ent.film_tv.long_movies"),
            ("Is it worth watching the extended editions of Lord of the Rings?", "ent.film_tv.directors_cut"),
            ("Why do sitcoms use laugh tracks?", "ent.film_tv.laugh_track"),
            ("What is the Criterion Collection?", "ent.film_tv.criterion"),
            ("Why do some games have multiple endings?", "ent.game_aspects.multiple_endings"),
            ("What are card sleeves for in board games?", "ent.game_aspects.card_sleeves"),
            ("How do I teach my kids to play chess?", "ent.game_aspects.teach_chess_kids"),
            ("How do I avoid getting sick on theme park rides?", "ent.outing_aspects.ride_sickness"),
            ("What is a single rider line?", "ent.outing_aspects.single_rider"),
            ("How early should I get to a general admission concert?", "ent.outing_aspects.ga_arrival"),
            ("What's the best time of day to post on Instagram?", "ent.social_aspects.best_time_to_post"),
            ("Should I post photos of my kids online?", "ent.social_aspects.kids_photos_online"),
            ("What's the difference between indie and alternative music?",
             "ent.music_aspects.indie_vs_alternative"),
            ("How much do pro gamers make?", "ent.game_aspects.esports_pay"),
            ("I'm going to my first film festival in the fall and I'm a bit anxious. How do I make the most of it?",
             "ent.film_tv.film_festival_tips"),
            ("My coworker keeps calling movies film noir. What makes something noir?", "ent.film_tv.noir"),
            ("My cousin says Parks and Rec is a mockumentary. What does that genre mean?",
             "ent.film_tv.mockumentary"),
            ("How do I start watching Doctor Who?", "ent.film_tv.doctor_who_start"),
            ("Why is Game of Thrones season 8 so hated?", "ent.film_tv.got_final_season"),
            ("What is the order of the Harry Potter movies?", "ent.watch_order.series"),
            ("How do I get an autograph at the stage door?", "ent.outing_aspects.stage_door"),
            ("What's the best strategy in Monopoly?", "ent.game_aspects.monopoly_strategy"),
            ("How does Ticketmaster presale work?", "ent.outing_aspects.presale"),
            ("Why do concerts sound so muddy from the back of the arena?", "ent.outing_aspects.concert_sound"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_near_misses(self):
        for msg, avoid in [
            ("Which pinot noir goes best with salmon?", "ent.film_tv.noir"),
            ("How do I balance work and family life?", "ent.game_aspects.board_game_balance"),
            ("I'm engaged! Where do we start planning the wedding?", "ent.social_aspects.engagement_metric"),
            ("How can I save money on groceries each week?", "ent.film_tv.cinema_save_money"),
            ("Is it rude to leave a party early?", "ent.social_aspects.untag_photo"),
            ("What are the best Halloween costumes for kids?", "ent.outing_aspects.halloween_park_kids"),
            ("I need to cancel my Netflix subscription. How?", "ent.film_tv.show_cancelled"),
            ("My flight got cancelled, what are my rights?", "ent.film_tv.show_cancelled"),
            ("My kid is so spoiled. How do I fix it?", "ent.film_tv.avoid_spoilers"),
            ("I want a short sleeve shirt for summer", "ent.game_aspects.card_sleeves"),
            ("I get carsick on long car rides. Any tips?", "ent.outing_aspects.ride_sickness"),
            ("What's the best time to post a letter?", "ent.social_aspects.best_time_to_post"),
            ("My photos of my kids at the park keep coming out blurry. What setting should I use?",
             "ent.social_aspects.kids_photos_online"),
            ("How do I get a baseball autograph from my favorite player?", "ent.outing_aspects.stage_door"),
            ("Is Order of the Phoenix the best Harry Potter movie?", "ent.watch_order.series"),
            ("She got so upset about the ending of her favorite show.", "ent.film_tv.got_final_season"),
            ("What should I wear to a film festival?", "music.concert.photography"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), "knowledge:" + avoid)


class EntertainmentTermsTest(unittest.TestCase):
    def test_terms(self):
        for msg, want in [
            ("What does breaking the fourth wall mean?", "glossary.def:fourth wall"),
            ("What is a MacGuffin in movies?", "glossary.def:macguffin"),
            ("What does NPC mean?", "glossary.def:npc"),
            ("What's a meeple?", "glossary.def:meeple"),
            ("Can you explain what a worker placement game is?", "glossary.def:worker placement"),
            ("What does nerf mean in Overwatch?", "glossary.def:nerf"),
            ("What is a jukebox musical?", "glossary.def:jukebox musical"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "glossary:" + want)

    def test_other_senses_stay_out(self):
        for msg, term in [("What is triple A?", "aaa game"), ("What does buff mean?", "buff"),
                          ("What is Meta?", "meta"), ("What's a revival?", "revival"),
                          ("What is a canon in music?", "canon"), ("What is grinding?", "grinding"),
                          ("What is a black box?", "black box theater")]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), "glossary:glossary.def:" + term)


if __name__ == "__main__":
    unittest.main()
